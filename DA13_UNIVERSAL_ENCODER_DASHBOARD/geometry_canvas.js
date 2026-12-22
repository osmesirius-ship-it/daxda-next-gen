/*
 * Copyright 2024-2026 Nicole Bess
 * SPDX-License-Identifier: AGPL-3.0-only OR LicenseRef-NicoleBess-Commercial
 *
 * Dual-licensed under the GNU Affero General Public License v3.0 (AGPL-3.0)
 * OR a separately executed formal Commercial License Contract with Nicole Bess.
 * See LICENSE and COMMERCIAL_LICENSE_CONTRACT_TEMPLATE.md for full terms.
 */

/**
 * Floating 3D Sacred Geometry Background Canvas
 * Renders rotating 3D Giza Pyramid, 4D Tesseract projection, Merkaba Star Tetrahedron,
 * concentric sacred-geometry rings, and subtle hex-glyph particles in phosphor green on black.
 */
(function (global) {
  "use strict";

  class SacredGeometryCanvas {
    constructor(canvasId) {
      this.canvas = document.getElementById(canvasId);
      if (!this.canvas) return;
      this.ctx = this.canvas.getContext("2d");
      this.energy = 0.25;      // 0.25 idle -> 1.0 during active cascade
      this.targetEnergy = 0.25;
      this.pulse = 0;
      this.t = 0;
      this.particles = [];
      this.shapes = [];

      this._initShapes();
      this._initParticles();
      this._resize();
      window.addEventListener("resize", () => this._resize());
      this._loop();
    }

    setActive(active) {
      this.targetEnergy = active ? 1.0 : 0.25;
    }

    triggerPulse() {
      this.pulse = 1.0;
    }

    _resize() {
      const dpr = Math.min(window.devicePixelRatio || 1, 2);
      this.w = window.innerWidth;
      this.h = window.innerHeight;
      this.canvas.width = Math.floor(this.w * dpr);
      this.canvas.height = Math.floor(this.h * dpr);
      this.canvas.style.width = this.w + "px";
      this.canvas.style.height = this.h + "px";
      this.ctx.setTransform(dpr, 0, 0, dpr, 0, 0);
    }

    _initShapes() {
      // 1. Great Pyramid (square base + apex + inner resonance pyramid)
      const pyrVerts = [
        [-1, 0.72, -1], [1, 0.72, -1], [1, 0.72, 1], [-1, 0.72, 1],
        [0, -1.05, 0],
        [0, 0.72, 0]
      ];
      const pyrEdges = [
        [0, 1], [1, 2], [2, 3], [3, 0],
        [0, 4], [1, 4], [2, 4], [3, 4],
        [0, 2], [1, 3], [4, 5]
      ];

      // 2. Merkaba (dual interlocking tetrahedra)
      const s = 0.95;
      const merkVerts = [
        [0, -1.25 * s, 0], [1.1 * s, 0.55 * s, 0], [-0.55 * s, 0.55 * s, 0.95 * s], [-0.55 * s, 0.55 * s, -0.95 * s],
        [0, 1.25 * s, 0], [-1.1 * s, -0.55 * s, 0], [0.55 * s, -0.55 * s, -0.95 * s], [0.55 * s, -0.55 * s, 0.95 * s]
      ];
      const merkEdges = [
        [0, 1], [0, 2], [0, 3], [1, 2], [2, 3], [3, 1],
        [4, 5], [4, 6], [4, 7], [5, 6], [6, 7], [7, 5]
      ];

      // 3. 4D Tesseract (16 vertices, 32 edges)
      const tessVerts = [];
      for (let i = 0; i < 16; i++) {
        tessVerts.push([
          (i & 1) ? 1 : -1,
          (i & 2) ? 1 : -1,
          (i & 4) ? 1 : -1,
          (i & 8) ? 1 : -1
        ]);
      }
      const tessEdges = [];
      for (let i = 0; i < 16; i++) {
        for (let b = 0; b < 4; b++) {
          const j = i ^ (1 << b);
          if (i < j) tessEdges.push([i, j]);
        }
      }

      // 4. Octahedron (nested dual)
      const octVerts = [
        [0, -1.2, 0], [0, 1.2, 0], [-1.1, 0, 0], [1.1, 0, 0], [0, 0, -1.1], [0, 0, 1.1]
      ];
      const octEdges = [
        [0, 2], [0, 3], [0, 4], [0, 5],
        [1, 2], [1, 3], [1, 4], [1, 5],
        [2, 4], [4, 3], [3, 5], [5, 2]
      ];

      this.shapes = [
        { type: "3d", verts: pyrVerts, edges: pyrEdges, rx: 0.14, ry: 0.84, size: 125, speedX: 0.18, speedY: 0.34, phase: 0.0, alpha: 0.32 },
        { type: "4d", verts: tessVerts, edges: tessEdges, rx: 0.86, ry: 0.22, size: 95, speedX: 0.28, speedY: 0.22, phase: 1.7, alpha: 0.26 },
        { type: "3d", verts: merkVerts, edges: merkEdges, rx: 0.12, ry: 0.20, size: 88, speedX: 0.24, speedY: -0.30, phase: 3.1, alpha: 0.25 },
        { type: "3d", verts: octVerts, edges: octEdges, rx: 0.88, ry: 0.78, size: 82, speedX: -0.22, speedY: 0.36, phase: 4.5, alpha: 0.24 }
      ];
    }

    _initParticles() {
      const glyphs = ["0", "1", "A", "D", "F", "13", "φ", "π", "Δ", "☉", "⟁", "0x"];
      this.particles = [];
      for (let i = 0; i < 42; i++) {
        this.particles.push({
          x: Math.random(),
          y: Math.random(),
          vy: 0.00018 + Math.random() * 0.00045,
          glyph: glyphs[i % glyphs.length],
          alpha: 0.08 + Math.random() * 0.16,
          size: 10 + (i % 3) * 2
        });
      }
    }

    _project3D(v, ax, ay, az, cx, cy, scale) {
      let [x, y, z] = v;
      // Rotate Y
      const cy1 = Math.cos(ay), sy1 = Math.sin(ay);
      let nx = x * cy1 - z * sy1;
      let nz = x * sy1 + z * cy1;
      x = nx; z = nz;
      // Rotate X
      const cx1 = Math.cos(ax), sx1 = Math.sin(ax);
      let ny = y * cx1 - z * sx1;
      nz = y * sx1 + z * cx1;
      y = ny; z = nz;
      // Rotate Z
      const cz1 = Math.cos(az), sz1 = Math.sin(az);
      nx = x * cz1 - y * sz1;
      ny = x * sz1 + y * cz1;
      x = nx; y = ny;

      const persp = 3.6 / (3.6 + z);
      return [cx + x * scale * persp, cy + y * scale * persp, persp];
    }

    _project4D(v, t, cx, cy, scale) {
      let [x, y, z, w] = v;
      // XW rotation
      const c1 = Math.cos(t * 0.45), s1 = Math.sin(t * 0.45);
      let nx = x * c1 - w * s1;
      let nw = x * s1 + w * c1;
      x = nx; w = nw;
      // YZ rotation
      const c2 = Math.cos(t * 0.31), s2 = Math.sin(t * 0.31);
      let ny = y * c2 - z * s2;
      let nz = y * s2 + z * c2;
      y = ny; z = nz;
      // ZW rotation
      const c3 = Math.cos(t * 0.23), s3 = Math.sin(t * 0.23);
      nz = z * c3 - w * s3;
      nw = z * s3 + w * c3;
      z = nz; w = nw;

      const wPersp = 2.4 / (2.8 - w);
      const x3 = x * wPersp, y3 = y * wPersp, z3 = z * wPersp;
      const persp = 3.6 / (3.8 + z3);
      return [cx + x3 * scale * 0.62 * persp, cy + y3 * scale * 0.62 * persp, persp];
    }

    _drawSacredRings(cx, cy, r) {
      const ctx = this.ctx;
      ctx.save();
      ctx.strokeStyle = `rgba(0, 255, 102, ${0.045 + this.pulse * 0.08})`;
      ctx.lineWidth = 1;
      ctx.beginPath();
      ctx.arc(cx, cy, r, 0, Math.PI * 2);
      ctx.stroke();

      ctx.setLineDash([4, 8]);
      ctx.beginPath();
      ctx.arc(cx, cy, r * 1.24, this.t * 0.15, this.t * 0.15 + Math.PI * 1.5);
      ctx.stroke();
      ctx.setLineDash([]);
      ctx.restore();
    }

    _loop() {
      const ctx = this.ctx;
      this.energy += (this.targetEnergy - this.energy) * 0.04;
      this.pulse *= 0.92;
      this.t += 0.012 * (0.65 + this.energy * 1.8);

      ctx.clearRect(0, 0, this.w, this.h);

      // Subtle radial grid glow
      const grad = ctx.createRadialGradient(this.w * 0.5, this.h * 0.45, 40, this.w * 0.5, this.h * 0.5, Math.max(this.w, this.h) * 0.72);
      grad.addColorStop(0, `rgba(0, 42, 18, ${0.22 + this.pulse * 0.12})`);
      grad.addColorStop(1, "rgba(2, 6, 4, 0)");
      ctx.fillStyle = grad;
      ctx.fillRect(0, 0, this.w, this.h);

      // Floating hex/glyph particles
      ctx.font = "11px 'JetBrains Mono', 'SF Mono', Menlo, monospace";
      for (const p of this.particles) {
        p.y -= p.vy * (0.7 + this.energy * 2.2);
        if (p.y < -0.04) { p.y = 1.04; p.x = Math.random(); }
        ctx.fillStyle = `rgba(0, 255, 102, ${p.alpha + this.pulse * 0.12})`;
        ctx.fillText(p.glyph, p.x * this.w, p.y * this.h);
      }

      // Floating 3D / 4D wireframe geometries
      for (const sh of this.shapes) {
        const cx = sh.rx * this.w + Math.sin(this.t * 0.4 + sh.phase) * 26;
        const cy = sh.ry * this.h + Math.cos(this.t * 0.35 + sh.phase) * 22;
        const scale = sh.size * (Math.min(this.w, 1440) / 1440) * (1 + this.pulse * 0.06);

        this._drawSacredRings(cx, cy, scale * 1.05);

        const projected = sh.type === "4d"
          ? sh.verts.map(v => this._project4D(v, this.t + sh.phase, cx, cy, scale))
          : sh.verts.map(v => this._project3D(
              v,
              this.t * sh.speedX + sh.phase,
              this.t * sh.speedY + sh.phase,
              Math.sin(this.t * 0.2 + sh.phase) * 0.35,
              cx, cy, scale
            ));

        const alpha = Math.min(0.85, sh.alpha + this.energy * 0.18 + this.pulse * 0.3);
        ctx.strokeStyle = `rgba(0, 255, 102, ${alpha})`;
        ctx.lineWidth = 1.15;
        ctx.beginPath();
        for (const [a, b] of sh.edges) {
          ctx.moveTo(projected[a][0], projected[a][1]);
          ctx.lineTo(projected[b][0], projected[b][1]);
        }
        ctx.stroke();

        // Glowing vertices
        ctx.fillStyle = `rgba(110, 255, 160, ${Math.min(0.95, alpha + 0.2)})`;
        for (const pt of projected) {
          ctx.beginPath();
          ctx.arc(pt[0], pt[1], 1.8, 0, Math.PI * 2);
          ctx.fill();
        }
      }

      requestAnimationFrame(() => this._loop());
    }
  }

  global.SacredGeometryCanvas = SacredGeometryCanvas;
})(window);
