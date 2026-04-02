const timeline = [
  { icon: "🎓", title: "Punjab College of IT", sub: "Intermediate in IT", period: "2023–2025", side: "left" },
  { icon: "🎓", title: "Bahria University", sub: "BSCS (Bachelor of Computer Science)", period: "2026–Present", side: "right" },
  { icon: "💻", title: "Part-time Web Developer", sub: "Freelance", period: "Ongoing", side: "left" },
  { icon: "🎬", title: "Videographer & Photo Editor", sub: "Filmora, CapCut, Lightroom, Alight Motion", period: "Ongoing", side: "right" },
  { icon: "🤝", title: "Social Worker", sub: "Community service alongside studies", period: "Ongoing", side: "left" },
  { icon: "🧠", title: "AI Specialist", sub: "Leveraging AI tools across all projects", period: "Ongoing", side: "right" },
];

const ExperienceSection = () => (
  <section id="experience" className="py-24 px-6">
    <div className="max-w-4xl mx-auto">
      <h2 className="scroll-reveal font-display text-4xl sm:text-5xl font-bold text-center mb-16">
        Experience & <span className="text-gold">Education</span>
      </h2>
      <div className="relative">
        {/* Center line */}
        <div className="absolute left-1/2 top-0 bottom-0 w-px bg-gold/20 -translate-x-1/2 hidden md:block" />
        <div className="absolute left-4 top-0 bottom-0 w-px bg-gold/20 md:hidden" />

        <div className="space-y-12">
          {timeline.map(({ icon, title, sub, period, side }, i) => (
            <div
              key={i}
              className={`${side === "left" ? "timeline-left" : "timeline-right"} scroll-reveal relative flex items-start gap-4 md:gap-0`}
            >
              {/* Mobile layout */}
              <div className="md:hidden flex gap-4 items-start">
                <div className="w-8 h-8 rounded-full glass-card flex items-center justify-center text-sm flex-shrink-0 border border-gold/30 z-10">
                  {icon}
                </div>
                <div className="glass-card rounded-xl p-4 card-hover flex-1">
                  <div className="font-display text-lg font-semibold text-foreground">{title}</div>
                  <div className="font-body text-sm text-foreground/50">{sub}</div>
                  <div className="font-body text-xs text-gold mt-1">{period}</div>
                </div>
              </div>

              {/* Desktop layout */}
              <div className="hidden md:grid md:grid-cols-[1fr_40px_1fr] w-full items-center">
                {side === "left" ? (
                  <>
                    <div className="glass-card rounded-xl p-5 card-hover text-right">
                      <div className="font-display text-lg font-semibold text-foreground">{title}</div>
                      <div className="font-body text-sm text-foreground/50">{sub}</div>
                      <div className="font-body text-xs text-gold mt-1">{period}</div>
                    </div>
                    <div className="flex justify-center">
                      <div className="w-8 h-8 rounded-full glass-card flex items-center justify-center text-sm border border-gold/30 z-10">
                        {icon}
                      </div>
                    </div>
                    <div />
                  </>
                ) : (
                  <>
                    <div />
                    <div className="flex justify-center">
                      <div className="w-8 h-8 rounded-full glass-card flex items-center justify-center text-sm border border-gold/30 z-10">
                        {icon}
                      </div>
                    </div>
                    <div className="glass-card rounded-xl p-5 card-hover">
                      <div className="font-display text-lg font-semibold text-foreground">{title}</div>
                      <div className="font-body text-sm text-foreground/50">{sub}</div>
                      <div className="font-body text-xs text-gold mt-1">{period}</div>
                    </div>
                  </>
                )}
              </div>
            </div>
          ))}
        </div>
      </div>
    </div>
  </section>
);

export default ExperienceSection;
