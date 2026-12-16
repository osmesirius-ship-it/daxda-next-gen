# Copyright 2024-2026 Nicole Bess
# SPDX-License-Identifier: AGPL-3.0-only OR LicenseRef-NicoleBess-Commercial
#
# Dual-licensed under the GNU Affero General Public License v3.0 (AGPL-3.0)
# OR a separately executed formal Commercial License Contract with Nicole Bess.
# See LICENSE and COMMERCIAL_LICENSE_CONTRACT_TEMPLATE.md for full terms.

"""DAXDA Post-Quantum Cryptography (PQC) Core Module (pqc_crypto.py).

Implements NIST-standardized post-quantum primitives:
  - NIST FIPS 204: ML-DSA (Dilithium) digital signatures (ML-DSA-44 / ML-DSA-65 / ML-DSA-87)
  - NIST FIPS 203: ML-KEM (Kyber) key encapsulation (ML-KEM-512 / ML-KEM-768 / ML-KEM-1024)
  - NIST FIPS 202: SHA3-512 / HMAC-SHA3-512 for 256-bit post-quantum Grover resilience

Backend priority:
  1. Native C (`pqcrypto` / PQClean) — sub-millisecond verification (~0.23 ms for ML-DSA-65)
  2. Pure Python fallback (`dilithium-py` + `kyber-py`)
"""

from __future__ import annotations

import hashlib
import hmac
import secrets
from dataclasses import dataclass
from typing import Any, Dict, Tuple

try:
    from pqcrypto import InvalidSignatureError as _PQCInvalidSignatureError
    from pqcrypto.sign import (
        ml_dsa_44 as _c_ml_dsa_44,
        ml_dsa_65 as _c_ml_dsa_65,
        ml_dsa_87 as _c_ml_dsa_87,
    )
    from pqcrypto.kem import (
        ml_kem_512 as _c_ml_kem_512,
        ml_kem_768 as _c_ml_kem_768,
        ml_kem_1024 as _c_ml_kem_1024,
    )

    PQC_BACKEND = "pqcrypto-native-c"
    _ML_DSA_SCHEMES: Dict[str, Any] = {
        "ML-DSA-44": _c_ml_dsa_44,
        "ML-DSA-65": _c_ml_dsa_65,
        "ML-DSA-87": _c_ml_dsa_87,
    }
    _ML_KEM_SCHEMES: Dict[str, Any] = {
        "ML-KEM-512": _c_ml_kem_512,
        "ML-KEM-768": _c_ml_kem_768,
        "ML-KEM-1024": _c_ml_kem_1024,
    }
except ImportError:
    from dilithium_py.ml_dsa import ML_DSA_44, ML_DSA_65, ML_DSA_87
    from kyber_py.ml_kem import ML_KEM_512, ML_KEM_768, ML_KEM_1024

    PQC_BACKEND = "pure-python-fallback"
    _PQCInvalidSignatureError = Exception
    _ML_DSA_SCHEMES = {
        "ML-DSA-44": ML_DSA_44,
        "ML-DSA-65": ML_DSA_65,
        "ML-DSA-87": ML_DSA_87,
    }
    _ML_KEM_SCHEMES = {
        "ML-KEM-512": ML_KEM_512,
        "ML-KEM-768": ML_KEM_768,
        "ML-KEM-1024": ML_KEM_1024,
    }

DEFAULT_SIGNATURE_ALGORITHM = "ML-DSA-65"  # NIST Security Category 3 (~AES-192)
DEFAULT_KEM_ALGORITHM = "ML-KEM-768"       # NIST Security Category 3 (~AES-192)


@dataclass(frozen=True)
class PQCKeyPair:
    """Post-quantum asymmetric keypair with SHA3-512 key fingerprint."""

    algorithm: str
    standard: str
    public_key: bytes
    secret_key: bytes
    key_id: str

    @property
    def public_key_hex(self) -> str:
        return self.public_key.hex()


def pq_hash(data: bytes) -> str:
    """Compute a 512-bit SHA3-512 hex digest (256-bit post-quantum Grover security)."""
    return hashlib.sha3_512(data).hexdigest()


def pq_hmac(key: bytes, data: bytes) -> str:
    """Compute an HMAC-SHA3-512 hex MAC."""
    return hmac.new(key, data, hashlib.sha3_512).hexdigest()


def dual_pq_seal(input_text: str, label: str, ts: float) -> str:
    """Compute a dual SHA3-512 seal: outer = SHA3-512(SHA3-512(input) || label || ts)."""
    inner = hashlib.sha3_512(input_text.encode("utf-8")).hexdigest()
    outer = hashlib.sha3_512(f"{inner}:{label}:{ts:.6f}".encode("utf-8")).hexdigest()
    return outer


def generate_csprng_secret(num_bytes: int = 64) -> bytes:
    """Generate a cryptographically secure random symmetric secret (default 512 bits)."""
    if num_bytes < 32:
        raise ValueError("Post-quantum symmetric secrets must be at least 32 bytes (256 bits).")
    return secrets.token_bytes(num_bytes)


def generate_signing_keypair(algorithm: str = DEFAULT_SIGNATURE_ALGORITHM) -> PQCKeyPair:
    """Generate a NIST FIPS 204 ML-DSA signing keypair."""
    scheme = _ML_DSA_SCHEMES.get(algorithm)
    if scheme is None:
        raise ValueError(f"Unsupported ML-DSA algorithm '{algorithm}'. Choose from {list(_ML_DSA_SCHEMES)}.")
    pk, sk = scheme.keygen()
    pk_bytes, sk_bytes = bytes(pk), bytes(sk)
    key_id = f"daxda-pqc-{algorithm.lower()}-{pq_hash(pk_bytes)[:16]}"
    return PQCKeyPair(
        algorithm=algorithm,
        standard="NIST-FIPS-204",
        public_key=pk_bytes,
        secret_key=sk_bytes,
        key_id=key_id,
    )


def sign_message(
    secret_key: bytes,
    message: bytes,
    algorithm: str = DEFAULT_SIGNATURE_ALGORITHM,
) -> bytes:
    """Sign a message using NIST FIPS 204 ML-DSA."""
    scheme = _ML_DSA_SCHEMES.get(algorithm)
    if scheme is None:
        raise ValueError(f"Unsupported ML-DSA algorithm '{algorithm}'.")
    return bytes(scheme.sign(secret_key, message))


def verify_signature(
    public_key: bytes,
    message: bytes,
    signature: bytes,
    algorithm: str = DEFAULT_SIGNATURE_ALGORITHM,
) -> bool:
    """Verify a NIST FIPS 204 ML-DSA signature."""
    scheme = _ML_DSA_SCHEMES.get(algorithm)
    if scheme is None:
        raise ValueError(f"Unsupported ML-DSA algorithm '{algorithm}'.")
    try:
        if PQC_BACKEND == "pqcrypto-native-c":
            scheme.verify(public_key, message, signature)
            return True
        return bool(scheme.verify(public_key, message, signature))
    except (_PQCInvalidSignatureError, Exception):
        return False


def generate_kem_keypair(algorithm: str = DEFAULT_KEM_ALGORITHM) -> PQCKeyPair:
    """Generate a NIST FIPS 203 ML-KEM key encapsulation keypair."""
    scheme = _ML_KEM_SCHEMES.get(algorithm)
    if scheme is None:
        raise ValueError(f"Unsupported ML-KEM algorithm '{algorithm}'. Choose from {list(_ML_KEM_SCHEMES)}.")
    ek, dk = scheme.keygen()
    ek_bytes, dk_bytes = bytes(ek), bytes(dk)
    key_id = f"daxda-kem-{algorithm.lower()}-{pq_hash(ek_bytes)[:16]}"
    return PQCKeyPair(
        algorithm=algorithm,
        standard="NIST-FIPS-203",
        public_key=ek_bytes,
        secret_key=dk_bytes,
        key_id=key_id,
    )


def kem_encapsulate(
    encapsulation_key: bytes,
    algorithm: str = DEFAULT_KEM_ALGORITHM,
) -> Tuple[bytes, bytes]:
    """Encapsulate a 256-bit shared secret using NIST FIPS 203 ML-KEM.

    Returns:
        (shared_secret, ciphertext)
    """
    scheme = _ML_KEM_SCHEMES.get(algorithm)
    if scheme is None:
        raise ValueError(f"Unsupported ML-KEM algorithm '{algorithm}'.")
    if PQC_BACKEND == "pqcrypto-native-c":
        ciphertext, shared_secret = scheme.encaps(encapsulation_key)
        return bytes(shared_secret), bytes(ciphertext)
    shared_secret, ciphertext = scheme.encaps(encapsulation_key)
    return bytes(shared_secret), bytes(ciphertext)


def kem_decapsulate(
    decapsulation_key: bytes,
    ciphertext: bytes,
    algorithm: str = DEFAULT_KEM_ALGORITHM,
) -> bytes:
    """Decapsulate a 256-bit shared secret using NIST FIPS 203 ML-KEM."""
    scheme = _ML_KEM_SCHEMES.get(algorithm)
    if scheme is None:
        raise ValueError(f"Unsupported ML-KEM algorithm '{algorithm}'.")
    return bytes(scheme.decaps(decapsulation_key, ciphertext))


def pqc_status_report() -> Dict[str, str]:
    """Return a structured summary of active DAXDA post-quantum standards."""
    return {
        "backend": PQC_BACKEND,
        "digital_signature": f"{DEFAULT_SIGNATURE_ALGORITHM} (NIST FIPS 204)",
        "key_encapsulation": f"{DEFAULT_KEM_ALGORITHM} (NIST FIPS 203)",
        "hash_algorithm": "SHA3-512 (NIST FIPS 202, 256-bit Grover bound)",
        "symmetric_mac": "HMAC-SHA3-512 (512-bit CSPRNG secret)",
        "status": "POST_QUANTUM_ACTIVE",
    }
