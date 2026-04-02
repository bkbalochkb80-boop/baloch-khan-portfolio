import { Github, Linkedin, Mail } from "lucide-react";
import { useState } from "react";

const contactCards = [
  { icon: <Mail size={20} />, label: "Email", value: "bkbalochkb80@gmail.com", href: "mailto:bkbalochkb80@gmail.com" },
  { icon: <Linkedin size={20} />, label: "LinkedIn", value: "Baloch Khan KB", href: "https://www.linkedin.com/in/baloch-khan-kb-175875370/" },
  { icon: <Github size={20} />, label: "GitHub", value: "bkbalochkb80-boop", href: "https://github.com/bkbalochkb80-boop" },
];

const ContactSection = () => {
  const [form, setForm] = useState({ name: "", email: "", message: "" });

  return (
    <section id="contact" className="py-24 px-6">
      <div className="max-w-4xl mx-auto">
        <h2 className="scroll-reveal font-display text-4xl sm:text-5xl font-bold text-center mb-4">
          Let's Build Something <span className="text-primary">Together</span>
        </h2>
        <p className="scroll-reveal text-center font-body text-foreground/40 mb-16">
          Reach out for collaborations, freelance projects, or just to say hello.
        </p>

        <div className="scroll-reveal grid sm:grid-cols-3 gap-4 mb-12">
          {contactCards.map(({ icon, label, value, href }) => (
            <a
              key={label}
              href={href}
              target="_blank"
              rel="noopener noreferrer"
              className="glass-card rounded-xl p-5 text-center card-hover group"
            >
              <div className="w-10 h-10 rounded-full bg-primary/10 flex items-center justify-center mx-auto mb-3 text-primary group-hover:bg-primary/20 transition-colors">
                {icon}
              </div>
              <div className="font-body text-sm font-semibold text-foreground mb-1">{label}</div>
              <div className="font-body text-xs text-foreground/40">{value}</div>
            </a>
          ))}
        </div>

        <form
          className="scroll-reveal glass-card rounded-xl p-8 space-y-5"
          onSubmit={(e) => {
            e.preventDefault();
            alert("Thanks for your message! I'll get back to you soon.");
            setForm({ name: "", email: "", message: "" });
          }}
        >
          <div className="grid sm:grid-cols-2 gap-5">
            <input
              type="text"
              placeholder="Your Name"
              value={form.name}
              onChange={(e) => setForm({ ...form, name: e.target.value })}
              required
              className="w-full px-4 py-3 rounded-lg bg-foreground/5 border border-primary/10 font-body text-sm text-foreground placeholder:text-foreground/30 focus:outline-none focus:border-primary/40 transition-colors"
            />
            <input
              type="email"
              placeholder="Your Email"
              value={form.email}
              onChange={(e) => setForm({ ...form, email: e.target.value })}
              required
              className="w-full px-4 py-3 rounded-lg bg-foreground/5 border border-primary/10 font-body text-sm text-foreground placeholder:text-foreground/30 focus:outline-none focus:border-primary/40 transition-colors"
            />
          </div>
          <textarea
            placeholder="Your Message"
            rows={5}
            value={form.message}
            onChange={(e) => setForm({ ...form, message: e.target.value })}
            required
            className="w-full px-4 py-3 rounded-lg bg-foreground/5 border border-primary/10 font-body text-sm text-foreground placeholder:text-foreground/30 focus:outline-none focus:border-primary/40 transition-colors resize-none"
          />
          <button
            type="submit"
            className="btn-ripple w-full py-3 rounded-lg bg-primary text-primary-foreground font-body text-sm tracking-wider uppercase font-semibold hover:bg-primary/90 transition-colors"
          >
            Send Message
          </button>
        </form>

        <p className="scroll-reveal text-center font-body text-sm text-foreground/30 mt-8">
          Also find me on <span className="text-primary">Fiverr</span> & <span className="text-primary">Upwork</span> for freelance projects.
        </p>
      </div>

      {/* Footer */}
      <div className="border-t border-primary/10 mt-20 pt-8 text-center">
        <p className="font-body text-sm text-foreground/30">
          © 2025 Baloch Khan KB — Crafted with passion.
        </p>
      </div>
    </section>
  );
};

export default ContactSection;