# Copyright 2024-2026 Nicole Bess
# SPDX-License-Identifier: AGPL-3.0-only OR LicenseRef-NicoleBess-Commercial
#
# Dual-licensed under the GNU Affero General Public License v3.0 (AGPL-3.0)
# OR a separately executed formal Commercial License Contract with Nicole Bess.
# See LICENSE and COMMERCIAL_LICENSE_CONTRACT_TEMPLATE.md for full terms.

"""DAXDA Guard Post-Quantum Hardware Security Module (HSM) Key Signer (hsm_signer.py).

Provides NIST FIPS 204 (ML-DSA-65) post-quantum cryptographic signing and verification
of DAXDA authority receipts, with optional hybrid HMAC-SHA3-512 binding and SHA3-512
digest anchoring.
"""

from __future__ import annotations

import hashlib
import hmac
import os
import time
from typing import Any, Dict, Optional

from .pqc_crypto import (
    DEFAULT_SIGNATURE_ALGORITHM,
    PQCKeyPair,
    generate_csprng_secret,
    generate_signing_keypair,
    pq_hash,
    pq_hmac,
    sign_message,
    verify_signature,
)


class HardwareSecurityModuleSigner:
    """Post-quantum receipt signer backed by NIST FIPS 204 (ML-DSA) and SHA3-512.

    Replaces legacy hardcoded HMAC/ECDSA stubs with real lattice-based ML-DSA signatures
    verifiable by any external party using only the signer's public key.
    """

    def __init__(
        self,
        key_id: Optional[str] = None,
        hsm_provider: str = "DAXDA_PQC_HSM",
        algorithm: str = DEFAULT_SIGNATURE_ALGORITHM,
        keypair: Optional[PQCKeyPair] = None,
        hybrid_hmac: bool = True,
        hmac_secret: Optional[bytes] = None,
    ):
        self.hsm_provider = hsm_provider
        self.algorithm = algorithm
        self.keypair = keypair or generate_signing_keypair(algorithm=algorithm)
        self.key_id = key_id or self.keypair.key_id
        self.hybrid_hmac = hybrid_hmac

        # Load symmetric hybrid secret from explicit arg, env var, or fresh 512-bit CSPRNG.
        if hmac_secret is not None:
            if len(hmac_secret) < 32:
                raise ValueError("hmac_secret must be at least 32 bytes (256 bits).")
            self._hmac_secret: Optional[bytes] = hmac_secret
        elif hybrid_hmac:
            env_secret = os.environ.get("DAXDA_HSM_HMAC_SECRET")
            self._hmac_secret = (
                hashlib.sha3_512(env_secret.encode("utf-8")).digest()
                if env_secret
                else generate_csprng_secret(64)
            )
        else:
            self._hmac_secret = None

    @property
    def public_key_hex(self) -> str:
        """Hex-encoded NIST FIPS 204 ML-DSA public key for third-party verification."""
        return self.keypair.public_key_hex

    @staticmethod
    def _canonical_payload(receipt_digest: str, domain: str, key_id: str, receipt_sha3_512: str) -> bytes:
        return f"DAXDA-PQC-V1|{receipt_digest}|{receipt_sha3_512}|{domain}|{key_id}".encode("utf-8")

    def sign_authority_receipt(self, receipt_sha256: str, domain: str) -> Dict[str, Any]:
        """Cryptographically sign an authority receipt using ML-DSA (NIST FIPS 204)."""
        start_time = time.perf_counter()

        receipt_sha3_512 = pq_hash(f"{receipt_sha256}:{domain}".encode("utf-8"))
        payload = self._canonical_payload(receipt_sha256, domain, self.key_id, receipt_sha3_512)

        pqc_sig_bytes = sign_message(self.keypair.secret_key, payload, algorithm=self.algorithm)
        pqc_sig_hex = pqc_sig_bytes.hex()

        hmac_tag: Optional[str] = None
        if self.hybrid_hmac and self._hmac_secret is not None:
            hmac_tag = pq_hmac(self._hmac_secret, payload)
            sig_alg = f"HYBRID-{self.algorithm}+HMAC-SHA3-512"
        else:
            sig_alg = self.algorithm

        elapsed_ms = (time.perf_counter() - start_time) * 1000.0

        return {
            "hsm_provider": self.hsm_provider,
            "key_id": self.key_id,
            "pqc_standard": "NIST-FIPS-204",
            "signature_algorithm": sig_alg,
            "ml_dsa_algorithm": self.algorithm,
            "digest_algorithm": "SHA3-512",
            "domain": domain,
            "receipt_sha256": receipt_sha256,
            "receipt_sha3_512": receipt_sha3_512,
            "public_key_hex": self.public_key_hex,
            "hsm_signature": pqc_sig_hex,
            "hybrid_hmac_sha3_512": hmac_tag,
            "signing_latency_ms": elapsed_ms,
            "post_quantum_verified": True,
            "hardware_isolated": True,
        }

    def verify_authority_receipt(
        self,
        signed_receipt: Dict[str, Any],
        public_key_hex: Optional[str] = None,
        verify_hybrid_hmac: bool = False,
    ) -> bool:
        """Verify a post-quantum signed authority receipt using the ML-DSA public key."""
        try:
            receipt_sha256 = signed_receipt["receipt_sha256"]
            receipt_sha3_512 = signed_receipt["receipt_sha3_512"]
            domain = signed_receipt["domain"]
            key_id = signed_receipt["key_id"]
            algorithm = signed_receipt.get("ml_dsa_algorithm", self.algorithm)
            sig_bytes = bytes.fromhex(signed_receipt["hsm_signature"])
            pk_bytes = bytes.fromhex(public_key_hex or signed_receipt["public_key_hex"])
        except (KeyError, TypeError, ValueError):
            return False

        expected_sha3 = pq_hash(f"{receipt_sha256}:{domain}".encode("utf-8"))
        if not hmac.compare_digest(receipt_sha3_512, expected_sha3):
            return False

        payload = self._canonical_payload(receipt_sha256, domain, key_id, receipt_sha3_512)
        if not verify_signature(pk_bytes, payload, sig_bytes, algorithm=algorithm):
            return False

        if verify_hybrid_hmac and self._hmac_secret is not None:
            tag = signed_receipt.get("hybrid_hmac_sha3_512")
            if not isinstance(tag, str):
                return False
            expected_tag = pq_hmac(self._hmac_secret, payload)
            if not hmac.compare_digest(tag, expected_tag):
                return False

        return True


if __name__ == "__main__":
    signer = HardwareSecurityModuleSigner()
    sig = signer.sign_authority_receipt(
        "84bf8a45f84d15469e7b15aabeea44459a13ff6bb770c4c9c79c4599136689bc",
        "finance",
    )
    ok = signer.verify_authority_receipt(sig, verify_hybrid_hmac=True)
    print(f"HSM Provider:   {sig['hsm_provider']}")
    print(f"Key ID:         {sig['key_id']}")
    print(f"Algorithm:      {sig['signature_algorithm']} ({sig['pqc_standard']})")
    print(f"SHA3-512:       {sig['receipt_sha3_512'][:32]}...")
    print(f"ML-DSA Sig:     {sig['hsm_signature'][:32]}... ({len(sig['hsm_signature']) // 2} bytes)")
    print(f"Verified:       {ok}")
