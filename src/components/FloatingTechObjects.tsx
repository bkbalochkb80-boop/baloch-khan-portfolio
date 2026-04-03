import { useEffect, useRef } from "react";

interface TechObject {
  x: number;
  y: number;
  baseX: number;
  baseY: number;
  size: number;
  speed: number;
  angle: number;
  symbol: string;
  opacity: number;
  rotation: number;
  rotSpeed: number;
}

const SYMBOLS = ["</>", "{ }", "01", ">>", "&&", "=>", "##", "AI", "px", "JS", "PY", "C+", "< >", "//"];

const FloatingTechObjects = () => {
  const containerRef = useRef<HTMLDivElement>(null);
  const mouseRef = useRef({ x: 0, y: 0 });
  const objectsRef = useRef<TechObject[]>([]);
  const animRef = useRef<number>(0);
  const elementsRef = useRef<HTMLDivElement[]>([]);

  useEffect(() => {
    const container = containerRef.current;
    if (!container) return;

    const count = 18;
    const objects: TechObject[] = [];
    const elements: HTMLDivElement[] = [];

    for (let i = 0; i < count; i++) {
      const x = Math.random() * 100;
      const y = Math.random() * 100;
      const obj: TechObject = {
        x,
        y,
        baseX: x,
        baseY: y,
        size: Math.random() * 16 + 12,
        speed: Math.random() * 0.3 + 0.1,
        angle: Math.random() * Math.PI * 2,
        symbol: SYMBOLS[Math.floor(Math.random() * SYMBOLS.length)],
        opacity: Math.random() * 0.15 + 0.05,
        rotation: Math.random() * 360,
        rotSpeed: (Math.random() - 0.5) * 0.5,
      };
      objects.push(obj);

      const el = document.createElement("div");
      el.textContent = obj.symbol;
      el.style.cssText = `
        position: absolute;
        font-family: 'DM Sans', monospace;
        font-size: ${obj.size}px;
        color: hsl(42 52% 54%);
        opacity: ${obj.opacity};
        pointer-events: none;
        will-change: transform;
        font-weight: 600;
        text-shadow: 0 0 20px hsl(42 52% 54% / 0.3);
        transition: opacity 0.3s;
      `;
      container.appendChild(el);
      elements.push(el);
    }

    objectsRef.current = objects;
    elementsRef.current = elements;

    const onMouseMove = (e: MouseEvent) => {
      const rect = container.getBoundingClientRect();
      mouseRef.current = {
        x: ((e.clientX - rect.left) / rect.width) * 100,
        y: ((e.clientY - rect.top) / rect.height) * 100,
      };
    };

    const animate = () => {
      const mx = mouseRef.current.x;
      const my = mouseRef.current.y;

      for (let i = 0; i < objects.length; i++) {
        const obj = objects[i];
        obj.angle += obj.speed * 0.02;
        obj.rotation += obj.rotSpeed;

        // Float around base position
        const floatX = Math.sin(obj.angle) * 2;
        const floatY = Math.cos(obj.angle * 0.7) * 2;

        // Cursor repulsion
        const dx = obj.baseX + floatX - mx;
        const dy = obj.baseY + floatY - my;
        const dist = Math.sqrt(dx * dx + dy * dy);
        const repelRadius = 15;
        let repelX = 0, repelY = 0;
        let extraOpacity = 0;

        if (dist < repelRadius && dist > 0) {
          const force = (1 - dist / repelRadius) * 8;
          repelX = (dx / dist) * force;
          repelY = (dy / dist) * force;
          extraOpacity = (1 - dist / repelRadius) * 0.3;
        }

        obj.x += ((obj.baseX + floatX + repelX) - obj.x) * 0.08;
        obj.y += ((obj.baseY + floatY + repelY) - obj.y) * 0.08;

        const el = elements[i];
        el.style.left = `${obj.x}%`;
        el.style.top = `${obj.y}%`;
        el.style.transform = `rotate(${obj.rotation}deg)`;
        el.style.opacity = `${obj.opacity + extraOpacity}`;
      }

      animRef.current = requestAnimationFrame(animate);
    };

    window.addEventListener("mousemove", onMouseMove);
    animate();

    return () => {
      window.removeEventListener("mousemove", onMouseMove);
      cancelAnimationFrame(animRef.current);
      elements.forEach((el) => el.remove());
    };
  }, []);

  return (
    <div
      ref={containerRef}
      className="fixed inset-0 pointer-events-none z-[1]"
      aria-hidden="true"
    />
  );
};

export default FloatingTechObjects;
