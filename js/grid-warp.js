/* ==========================================================================
   Interactive Gravitational / Lens-Bulge Background Grid
   - 60fps HiDPI <canvas> synced with scroll & [data-theme="light" | "dark"]
   - Zero-CPU idle sleep once spring-interpolated cursor settles
   - Gracefully skips on touch-only devices & prefers-reduced-motion
   ========================================================================== */

const CELL_SIZE = 44;
const LENS_RADIUS = 215;
const BULGE_AMPLITUDE = 50; // ~14.3px peak radial displacement at r ~= 0.45 * R
const SAMPLE_STEP = 12;

function initWarpGrid() {
  if (typeof window === "undefined" || typeof document === "undefined") return;
  if (window.matchMedia?.("(prefers-reduced-motion: reduce)").matches) return;
  if (document.querySelector(".bg-grid-canvas")) return;

  const canvas = document.createElement("canvas");
  canvas.className = "bg-grid-canvas";
  canvas.setAttribute("aria-hidden", "true");

  const ctx = canvas.getContext("2d", { alpha: true });
  if (!ctx) return;

  document.documentElement.classList.add("has-warp-grid");
  document.body.prepend(canvas);

  let width = 0;
  let height = 0;
  let dpr = 1;

  let targetX = -9999;
  let targetY = -9999;
  let curX = -9999;
  let curY = -9999;
  let targetStrength = 0;
  let strength = 0;
  let rafId = 0;
  let initializedPointer = false;

  function getPalette() {
    const isDark = document.documentElement.getAttribute("data-theme") === "dark";
    return isDark
      ? {
          baseLine: "rgba(30, 41, 59, 0.48)",
          lensCenter: (a) => `rgba(59, 130, 246, ${(0.36 * a).toFixed(3)})`,
          lensMid: (a) => `rgba(6, 182, 212, ${(0.16 * a).toFixed(3)})`,
          nodeDot: (a) => `rgba(125, 211, 252, ${(0.42 * a).toFixed(3)})`,
        }
      : {
          baseLine: "rgba(203, 213, 225, 0.52)",
          lensCenter: (a) => `rgba(37, 99, 235, ${(0.28 * a).toFixed(3)})`,
          lensMid: (a) => `rgba(8, 145, 178, ${(0.13 * a).toFixed(3)})`,
          nodeDot: (a) => `rgba(37, 99, 235, ${(0.32 * a).toFixed(3)})`,
        };
  }

  function resize() {
    width = window.innerWidth;
    height = window.innerHeight;
    dpr = Math.min(window.devicePixelRatio || 1, 2);
    canvas.width = Math.round(width * dpr);
    canvas.height = Math.round(height * dpr);
    ctx.setTransform(dpr, 0, 0, dpr, 0, 0);
    scheduleFrame();
  }

  // Smooth C2 radial lens displacement around (curX, curY)
  function displacePoint(x, y, amp) {
    const dx = x - curX;
    const dy = y - curY;
    const r2 = dx * dx + dy * dy;
    const R2 = LENS_RADIUS * LENS_RADIUS;
    if (r2 >= R2 || r2 < 1e-4) return [x, y];

    const r = Math.sqrt(r2);
    const u = r / LENS_RADIUS; // 0..1
    const falloff = 1 - u * u;
    const push = amp * u * falloff * falloff; // 0 at center, smooth peak at 0.45R, 0 at R
    const scale = push / r;
    return [x + dx * scale, y + dy * scale];
  }

  function traceVerticalLine(x0, amp, yStart, yEnd) {
    const dx = Math.abs(x0 - curX);
    if (amp <= 0.05 || dx >= LENS_RADIUS) {
      ctx.moveTo(x0 + 0.5, yStart);
      ctx.lineTo(x0 + 0.5, yEnd);
      return;
    }
    const spanY = Math.sqrt(LENS_RADIUS * LENS_RADIUS - dx * dx);
    const warpTop = Math.max(yStart, curY - spanY - SAMPLE_STEP);
    const warpBot = Math.min(yEnd, curY + spanY + SAMPLE_STEP);

    ctx.moveTo(x0 + 0.5, yStart);
    if (warpTop > yStart) {
      ctx.lineTo(x0 + 0.5, warpTop);
    }
    for (let y = warpTop; y <= warpBot; y += SAMPLE_STEP) {
      const [wx, wy] = displacePoint(x0, y, amp);
      ctx.lineTo(wx + 0.5, wy);
    }
    const [endWx, endWy] = displacePoint(x0, warpBot, amp);
    ctx.lineTo(endWx + 0.5, endWy);
    if (warpBot < yEnd) {
      ctx.lineTo(x0 + 0.5, yEnd);
    }
  }

  function traceHorizontalLine(y0, amp, xStart, xEnd) {
    const dy = Math.abs(y0 - curY);
    if (amp <= 0.05 || dy >= LENS_RADIUS) {
      ctx.moveTo(xStart, y0 + 0.5);
      ctx.lineTo(xEnd, y0 + 0.5);
      return;
    }
    const spanX = Math.sqrt(LENS_RADIUS * LENS_RADIUS - dy * dy);
    const warpLeft = Math.max(xStart, curX - spanX - SAMPLE_STEP);
    const warpRight = Math.min(xEnd, curX + spanX + SAMPLE_STEP);

    ctx.moveTo(xStart, y0 + 0.5);
    if (warpLeft > xStart) {
      ctx.lineTo(warpLeft, y0 + 0.5);
    }
    for (let x = warpLeft; x <= warpRight; x += SAMPLE_STEP) {
      const [wx, wy] = displacePoint(x, y0, amp);
      ctx.lineTo(wx, wy + 0.5);
    }
    const [endWx, endWy] = displacePoint(warpRight, y0, amp);
    ctx.lineTo(endWx, endWy + 0.5);
    if (warpRight < xEnd) {
      ctx.lineTo(xEnd, y0 + 0.5);
    }
  }

  function draw() {
    ctx.clearRect(0, 0, width, height);
    const palette = getPalette();
    const amp = BULGE_AMPLITUDE * strength;

    const scrollOffsetX = -(window.scrollX % CELL_SIZE);
    const scrollOffsetY = -(window.scrollY % CELL_SIZE);

    // Pass 1: Full-viewport base grid
    ctx.beginPath();
    for (let x = scrollOffsetX; x <= width + CELL_SIZE; x += CELL_SIZE) {
      traceVerticalLine(x, amp, 0, height);
    }
    for (let y = scrollOffsetY; y <= height + CELL_SIZE; y += CELL_SIZE) {
      traceHorizontalLine(y, amp, 0, width);
    }
    ctx.lineWidth = 1;
    ctx.strokeStyle = palette.baseLine;
    ctx.stroke();

    // Pass 2: Subtle lens accent highlight & warped intersection nodes inside radius
    if (strength > 0.015) {
      const minX = Math.max(scrollOffsetX, curX - LENS_RADIUS - CELL_SIZE);
      const maxX = Math.min(width + CELL_SIZE, curX + LENS_RADIUS + CELL_SIZE);
      const minY = Math.max(scrollOffsetY, curY - LENS_RADIUS - CELL_SIZE);
      const maxY = Math.min(height + CELL_SIZE, curY + LENS_RADIUS + CELL_SIZE);

      const startGridX = scrollOffsetX + Math.floor((minX - scrollOffsetX) / CELL_SIZE) * CELL_SIZE;
      const startGridY = scrollOffsetY + Math.floor((minY - scrollOffsetY) / CELL_SIZE) * CELL_SIZE;

      ctx.save();
      ctx.beginPath();
      ctx.arc(curX, curY, LENS_RADIUS, 0, Math.PI * 2);
      ctx.clip();

      ctx.beginPath();
      const yTop = Math.max(0, curY - LENS_RADIUS);
      const yBot = Math.min(height, curY + LENS_RADIUS);
      const xLeft = Math.max(0, curX - LENS_RADIUS);
      const xRight = Math.min(width, curX + LENS_RADIUS);

      for (let x = startGridX; x <= maxX; x += CELL_SIZE) {
        traceVerticalLine(x, amp, yTop, yBot);
      }
      for (let y = startGridY; y <= maxY; y += CELL_SIZE) {
        traceHorizontalLine(y, amp, xLeft, xRight);
      }

      const grad = ctx.createRadialGradient(curX, curY, 0, curX, curY, LENS_RADIUS);
      grad.addColorStop(0, palette.lensCenter(strength));
      grad.addColorStop(0.52, palette.lensMid(strength));
      grad.addColorStop(1, "rgba(0, 0, 0, 0)");
      ctx.lineWidth = 1.15;
      ctx.strokeStyle = grad;
      ctx.stroke();

      // Subtle intersection vertices near focal region
      const dotRadius = LENS_RADIUS * 0.68;
      const dotR2 = dotRadius * dotRadius;
      for (let x = startGridX; x <= maxX; x += CELL_SIZE) {
        for (let y = startGridY; y <= maxY; y += CELL_SIZE) {
          const dx = x - curX;
          const dy = y - curY;
          const d2 = dx * dx + dy * dy;
          if (d2 < dotR2) {
            const [wx, wy] = displacePoint(x, y, amp);
            const fall = 1 - Math.sqrt(d2) / dotRadius;
            ctx.fillStyle = palette.nodeDot(strength * fall);
            ctx.beginPath();
            ctx.arc(wx + 0.5, wy + 0.5, 1.35, 0, Math.PI * 2);
            ctx.fill();
          }
        }
      }
      ctx.restore();
    }
  }

  function tick() {
    rafId = 0;
    curX += (targetX - curX) * 0.22;
    curY += (targetY - curY) * 0.22;
    const lerpRate = targetStrength > strength ? 0.14 : 0.08;
    strength += (targetStrength - strength) * lerpRate;

    draw();

    const posDelta = Math.hypot(targetX - curX, targetY - curY);
    const strDelta = Math.abs(targetStrength - strength);
    if (posDelta > 0.15 || strDelta > 0.004) {
      rafId = window.requestAnimationFrame(tick);
    } else {
      curX = targetX;
      curY = targetY;
      strength = targetStrength;
      draw();
    }
  }

  function scheduleFrame() {
    if (!rafId) {
      rafId = window.requestAnimationFrame(tick);
    }
  }

  window.addEventListener(
    "pointermove",
    (e) => {
      if (e.pointerType === "touch") return;
      targetX = e.clientX;
      targetY = e.clientY;
      if (!initializedPointer) {
        curX = targetX;
        curY = targetY;
        initializedPointer = true;
      }
      targetStrength = 1;
      scheduleFrame();
    },
    { passive: true }
  );

  document.addEventListener(
    "mouseleave",
    () => {
      targetStrength = 0;
      scheduleFrame();
    },
    { passive: true }
  );

  window.addEventListener(
    "blur",
    () => {
      targetStrength = 0;
      scheduleFrame();
    },
    { passive: true }
  );

  window.addEventListener("scroll", scheduleFrame, { passive: true });
  window.addEventListener("resize", resize, { passive: true });

  // Repaint immediately when Light / Dark theme toggles
  const themeObserver = new MutationObserver(() => scheduleFrame());
  themeObserver.observe(document.documentElement, {
    attributes: true,
    attributeFilter: ["data-theme"],
  });

  resize();
}

if (document.readyState === "loading") {
  document.addEventListener("DOMContentLoaded", initWarpGrid, { once: true });
} else {
  initWarpGrid();
}
