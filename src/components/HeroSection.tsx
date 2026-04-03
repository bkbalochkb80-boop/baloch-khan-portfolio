import { useEffect, useRef, useState } from "react";
import { Github, Linkedin, Mail, ChevronDown } from "lucide-react";

const HeroSection = () => {
  const canvasRef = useRef<HTMLCanvasElement>(null);
  const [tagline, setTagline] = useState("");
  const fullTagline = "Where Code Meets Creativity — Building the Future, One Line at a Time.";

  // Typewriter
  useEffect(() => {
    let i = 0;
    const interval = setInterval(() => {
      if (i <= fullTagline.length) {
        setTagline(fullTagline.slice(0, i));
        i++;
      } else {
        clearInterval(interval);
      }
    }, 40);
    return () => clearInterval(interval);
  }, []);

  // Particle canvas
  useEffect(() => {
    const canvas = canvasRef.current;
    if (!canvas) return;
    const ctx = canvas.getContext("2d")!;
    let animId: number;
    let w = (canvas.width = canvas.offsetWidth);
    let h = (canvas.height = canvas.offsetHeight);

    const particles: { x: number; y: number; vx: number; vy: number; r: number; o: number }[] = [];
    const count = Math.min(100, Math.floor((w * h) / 8000));
    for (let i = 0; i < count; i++) {
      particles.push({
        x: Math.random() * w,
        y: Math.random() * h,
        vx: (Math.random() - 0.5) * 0.4,
        vy: (Math.random() - 0.5) * 0.4,
        r: Math.random() * 1.5 + 0.5,
        o: Math.random() * 0.5 + 0.2,
      });
    }

    const draw = () => {
      ctx.clearRect(0, 0, w, h);
      for (const p of particles) {
        p.x += p.vx;
        p.y += p.vy;
        if (p.x < 0) p.x = w;
        if (p.x > w) p.x = 0;
        if (p.y < 0) p.y = h;
        if (p.y > h) p.y = 0;
        ctx.beginPath();
        ctx.arc(p.x, p.y, p.r, 0, Math.PI * 2);
        ctx.fillStyle = `rgba(201,168,76,${p.o})`;
        ctx.fill();
      }
      for (let i = 0; i < particles.length; i++) {
        for (let j = i + 1; j < particles.length; j++) {
          const dx = particles[i].x - particles[j].x;
          const dy = particles[i].y - particles[j].y;
          const dist = Math.sqrt(dx * dx + dy * dy);
          if (dist < 120) {
            ctx.beginPath();
            ctx.moveTo(particles[i].x, particles[i].y);
            ctx.lineTo(particles[j].x, particles[j].y);
            ctx.strokeStyle = `rgba(201,168,76,${0.1 * (1 - dist / 120)})`;
            ctx.stroke();
          }
        }
      }
      animId = requestAnimationFrame(draw);
    };
    draw();

    const resize = () => {
      w = canvas.width = canvas.offsetWidth;
      h = canvas.height = canvas.offsetHeight;
    };
    window.addEventListener("resize", resize);
    return () => {
      cancelAnimationFrame(animId);
      window.removeEventListener("resize", resize);
    };
  }, []);

  return (
    <section id="hero" className="relative min-h-screen flex items-center justify-center overflow-hidden">
      <canvas ref={canvasRef} className="absolute inset-0 w-full h-full" />

      {/* Floating social icons */}
      <div className="hidden md:flex flex-col gap-6 fixed left-6 top-1/2 -translate-y-1/2 z-40">
        {[
          { icon: <Github size={18} />, href: "https://github.com/bkbalochkb80-boop" },
          { icon: <Linkedin size={18} />, href: "https://www.linkedin.com/in/baloch-khan-kb-175875370/" },
          { icon: <Mail size={18} />, href: "mailto:bkbalochkb80@gmail.com" },
        ].map(({ icon, href }, i) => (
          <a
            key={i}
            href={href}
            target="_blank"
            rel="noopener noreferrer"
            className="w-10 h-10 rounded-full glass-card flex items-center justify-center text-foreground/60 hover:text-primary hover:border-primary/50 transition-all duration-300"
          >
            {icon}
          </a>
        ))}
        <div className="w-px h-20 bg-primary/20 mx-auto" />
      </div>

      <div className="relative z-10 text-center px-6 max-w-4xl">
        <h1 className="font-display text-5xl sm:text-7xl md:text-8xl font-bold text-foreground tracking-wide mb-6 leading-tight">
          Baloch Khan <span className="text-primary">KB</span>
        </h1>
        <p className="font-body text-lg sm:text-xl text-foreground/60 max-w-2xl mx-auto mb-10 min-h-[2em]">
          <span className="typewriter-cursor pr-1">{tagline}</span>
        </p>
        <div className="flex flex-col sm:flex-row gap-4 justify-center">
          <a
            href="#projects"
            onClick={(e) => { e.preventDefault(); document.querySelector("#projects")?.scrollIntoView({ behavior: "smooth" }); }}
            className="btn-ripple px-8 py-3 rounded-lg border border-primary text-primary font-body text-sm tracking-wider uppercase hover:bg-primary/10 transition-colors"
          >
            View My Work
          </a>
          <a
            href="/Baloch_CV.pdf"
            download
            className="btn-ripple px-8 py-3 rounded-lg bg-primary text-primary-foreground font-body text-sm tracking-wider uppercase hover:bg-primary/90 transition-colors font-semibold"
          >
            Download Resume
          </a>
        </div>
      </div>

      {/* Scroll indicator */}
      <div className="absolute bottom-8 left-1/2 bounce-arrow text-foreground/30">
        <ChevronDown size={28} />
      </div>
    </section>
  );
};

export default HeroSection;