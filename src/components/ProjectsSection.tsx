const projects = [
  {
    name: "Banking Management System",
    desc: "A console-based full-featured banking app with account creation, transactions, balance inquiry, and admin controls.",
    tech: ["Python"],
    codeUrl: "/projects/banking_system.py",
  },
  {
    name: "ATM Management System",
    desc: "Simulates ATM operations including PIN verification, withdrawals, deposits, and mini-statements.",
    tech: ["Python"],
    codeUrl: "/projects/atm_system.py",
  },
  {
    name: "Bus Ticketing System",
    desc: "Digital ticket booking system with seat selection, fare calculation, and receipt generation.",
    tech: ["Python"],
    codeUrl: "/projects/bus_ticketing.py",
  },
  {
    name: "Bus Ticketing System (C++)",
    desc: "Same concept rebuilt in C++ with object-oriented design and file handling.",
    tech: ["C++"],
    codeUrl: "/projects/bus_ticketing.cpp",
  },
  {
    name: "University Management System",
    desc: "Academic project manager with student records, course enrollment, and grade tracking.",
    tech: ["C", "C++"],
    codeUrl: "/projects/university_system.cpp",
  },
];

const ProjectsSection = () => (
  <section id="projects" className="py-24 px-6">
    <div className="max-w-6xl mx-auto">
      <h2 className="scroll-reveal font-display text-4xl sm:text-5xl font-bold text-center mb-16">
        My <span className="text-primary">Projects</span>
      </h2>
      <div className="grid sm:grid-cols-2 lg:grid-cols-3 gap-6">
        {projects.map(({ name, desc, tech, codeUrl }) => (
          <div key={name} className="scroll-reveal glass-card rounded-xl p-6 card-hover group flex flex-col">
            <h3 className="font-display text-xl font-semibold mb-3 text-foreground group-hover:text-primary transition-colors">
              {name}
            </h3>
            <p className="font-body text-sm text-foreground/50 mb-4 flex-1">{desc}</p>
            <div className="flex flex-wrap gap-2 mb-4">
              {tech.map((t) => (
                <span key={t} className="px-2 py-0.5 text-xs font-body rounded bg-primary/10 text-primary border border-primary/20">
                  {t}
                </span>
              ))}
            </div>
            <a
              href={codeUrl}
              target="_blank"
              rel="noopener noreferrer"
              className="btn-ripple w-full py-2 rounded-lg border border-primary/30 text-primary text-sm font-body text-center opacity-0 group-hover:opacity-100 transition-opacity hover:bg-primary/10"
            >
              View Project
            </a>
          </div>
        ))}
      </div>
    </div>
  </section>
);

export default ProjectsSection;