import { useEffect, useRef } from "react";

const categories = [
  {
    title: "💻 Languages & Dev",
    skills: [
      { name: "HTML/CSS", pct: 90 },
      { name: "JavaScript", pct: 78 },
      { name: "Python", pct: 85 },
      { name: "C++", pct: 75 },
      { name: "C", pct: 70 },
    ],
  },
  {
    title: "🎨 Design & Creative",
    skills: [
      { name: "UI/UX (Canva)", pct: 88 },
      { name: "Graphic Design", pct: 85 },
      { name: "Video Editing", pct: 90 },
      { name: "Photo Editing", pct: 85 },
    ],
  },
  {
    title: "🤖 AI & Tools",
    skills: [
      { name: "AI Tools", pct: 95 },
      { name: "Linux OS", pct: 60 },
      { name: "Web Development", pct: 80 },
    ],
  },
  {
    title: "💼 Business & Marketing",
    skills: [
      { name: "Digital Marketing", pct: 80 },
      { name: "Freelancing", pct: 85 },
      { name: "Networking", pct: 75 },
    ],
  },
];

const SkillsSection = () => {
  const ref = useRef<HTMLDivElement>(null);

  useEffect(() => {
    const observer = new IntersectionObserver(
      (entries) => {
        entries.forEach((e) => {
          if (e.isIntersecting) {
            e.target.querySelectorAll<HTMLDivElement>(".skill-bar-fill").forEach((bar) => {
              bar.style.width = bar.dataset.pct + "%";
            });
          }
        });
      },
      { threshold: 0.2 }
    );
    if (ref.current) observer.observe(ref.current);
    return () => observer.disconnect();
  }, []);

  return (
    <section id="skills" className="py-24 px-6" ref={ref}>
      <div className="max-w-6xl mx-auto">
        <h2 className="scroll-reveal font-display text-4xl sm:text-5xl font-bold text-center mb-16">
          My <span className="text-primary">Skills</span>
        </h2>
        <div className="grid md:grid-cols-2 gap-8">
          {categories.map(({ title, skills }) => (
            <div key={title} className="scroll-reveal glass-card rounded-xl p-6 card-hover">
              <h3 className="font-display text-xl font-semibold mb-6 text-foreground">{title}</h3>
              <div className="space-y-4">
                {skills.map(({ name, pct }) => (
                  <div key={name}>
                    <div className="flex justify-between mb-1">
                      <span className="font-body text-sm text-foreground/70">{name}</span>
                      <span className="font-body text-sm text-primary">{pct}%</span>
                    </div>
                    <div className="w-full h-1.5 rounded-full bg-foreground/10">
                      <div
                        className="skill-bar-fill h-full rounded-full bg-gradient-to-r from-primary/70 to-primary"
                        data-pct={pct}
                      />
                    </div>
                  </div>
                ))}
              </div>
            </div>
          ))}
        </div>
      </div>
    </section>
  );
};

export default SkillsSection;