const stats = [
  { value: "3+", label: "Years Experience" },
  { value: "10+", label: "Projects" },
  { value: "4", label: "Platforms" },
  { value: "2", label: "Degrees" },
];

const softSkills = ["Freelancing", "Digital Marketing", "Networking", "Social Work", "Graphic Design"];

const AboutSection = () => (
  <section id="about" className="py-24 px-6">
    <div className="max-w-6xl mx-auto">
      <h2 className="scroll-reveal font-display text-4xl sm:text-5xl font-bold text-center mb-16">
        About <span className="text-gold">Me</span>
      </h2>

      <div className="scroll-reveal grid md:grid-cols-2 gap-12 items-center">
        {/* Monogram */}
        <div className="flex justify-center">
          <div className="relative w-56 h-56 float-anim">
            <div className="absolute inset-0 rounded-full bg-gold/5 border border-gold/30" />
            <div className="absolute inset-4 rounded-full bg-gold/10 border border-gold/20 flex items-center justify-center">
              <span className="font-display text-6xl font-bold text-gold">BK</span>
            </div>
            <div className="absolute inset-0 rounded-full border border-gold/10 animate-pulse" style={{ animationDuration: "3s" }} />
          </div>
        </div>

        {/* Bio */}
        <div>
          <p className="font-body text-foreground/70 leading-relaxed mb-8 text-base">
            I'm Baloch Khan KB — a BSCS student at Bahria University and a passionate multi-disciplinary tech enthusiast with 3–5 years of hands-on experience. I build elegant web experiences, design stunning visuals, edit cinematic videos, and leverage AI tools to accelerate every project. From writing clean Python scripts to crafting pixel-perfect UIs, I bridge the gap between logic and creativity. Currently available for freelance projects and open to exciting internship opportunities.
          </p>
          <div className="flex flex-wrap gap-2 mb-8">
            {softSkills.map((s) => (
              <span key={s} className="px-3 py-1 text-xs font-body rounded-full glass-card text-foreground/60 border border-gold/15">
                {s}
              </span>
            ))}
          </div>
        </div>
      </div>

      {/* Stats */}
      <div className="scroll-reveal grid grid-cols-2 md:grid-cols-4 gap-6 mt-16">
        {stats.map(({ value, label }) => (
          <div key={label} className="glass-card rounded-xl p-6 text-center card-hover">
            <div className="font-display text-3xl font-bold text-gold mb-1">{value}</div>
            <div className="font-body text-sm text-foreground/50">{label}</div>
          </div>
        ))}
      </div>
    </div>
  </section>
);

export default AboutSection;
