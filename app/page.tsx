import { Button } from "@/components/ui/button";
import { Card, CardContent, CardHeader, CardTitle } from "@/components/ui/card";
import { Anchor, Zap, Shield, Compass, Award, TrendingUp } from "lucide-react";

export default function Home() {
  return (
    <div className="min-h-screen bg-background">
      {/* Navigation */}
      <nav className="sticky top-0 z-50 bg-white/80 backdrop-blur-md border-b border-border">
        <div className="container flex items-center justify-between h-16">
          <div className="flex items-center gap-2">
            <Anchor className="w-6 h-6 text-primary" />
            <span className="text-xl font-bold text-foreground">Frigate Jet</span>
          </div>
          <div className="hidden md:flex items-center gap-8">
            <a href="#features" className="text-sm text-foreground/70 hover:text-foreground transition">Features</a>
            <a href="#specs" className="text-sm text-foreground/70 hover:text-foreground transition">Specifications</a>
            <a href="#expedition" className="text-sm text-foreground/70 hover:text-foreground transition">Expedition</a>
            <a href="#comparison" className="text-sm text-foreground/70 hover:text-foreground transition">Comparison</a>
          </div>
          <Button className="bg-primary hover:bg-primary/90 text-primary-foreground">Get Started</Button>
        </div>
      </nav>

      {/* Hero Section */}
      <section className="relative overflow-hidden bg-gradient-to-br from-slate-900 via-slate-800 to-slate-900 py-24 md:py-32">
        <div className="absolute inset-0 opacity-20">
          <div className="absolute top-0 left-1/4 w-96 h-96 bg-primary/20 rounded-full blur-3xl"></div>
          <div className="absolute bottom-0 right-1/4 w-96 h-96 bg-accent/20 rounded-full blur-3xl"></div>
        </div>
        
        <div className="container relative z-10">
          <div className="grid md:grid-cols-2 gap-12 items-center">
            <div className="space-y-6">
              <div className="inline-block px-4 py-2 bg-primary/10 rounded-full border border-primary/30">
                <span className="text-sm font-semibold text-primary">Engineered for Extremes</span>
              </div>
              <h1 className="text-5xl md:text-6xl font-bold text-white leading-tight">
                Master Any Water
              </h1>
              <p className="text-lg text-slate-300 leading-relaxed">
                Experience the ultimate PVC jet boat with reinforced aluminum frame. Designed for shallow rivers, extreme expeditions, and professional operations.
              </p>
              <div className="flex gap-4 pt-4">
                <Button size="lg" className="bg-primary hover:bg-primary/90 text-primary-foreground">
                  Explore Models
                </Button>
                <Button size="lg" variant="outline" className="border-slate-400 text-white hover:bg-white/10">
                  Watch Demo
                </Button>
              </div>
            </div>
            <div className="relative h-96 md:h-full">
              <img 
                src="https://d2xsxph8kpxj0f.cloudfront.net/310519663120918801/cnzzc67KyJhjPXj2vRQfau/frigate-hero-river-5mJLBbNgggbVY77gHt7PPN.webp"
                alt="Frigate Jet Boat in Mountain River"
                className="w-full h-full object-cover rounded-2xl shadow-2xl"
              />
              <div className="absolute inset-0 bg-gradient-to-t from-slate-900/50 to-transparent rounded-2xl"></div>
            </div>
          </div>
        </div>
      </section>

      {/* Key Features */}
      <section id="features" className="py-20 md:py-28 bg-white">
        <div className="container">
          <div className="text-center mb-16">
            <h2 className="text-4xl md:text-5xl font-bold text-foreground mb-4">
              Built for Performance
            </h2>
            <p className="text-lg text-foreground/60 max-w-2xl mx-auto">
              Advanced engineering meets practical design in every Frigate Jet boat
            </p>
          </div>

          <div className="grid md:grid-cols-3 gap-8">
            {[
              {
                icon: Shield,
                title: "Reinforced Hull",
                description: "Armored PVC bottom with multi-balloon design for extreme shallow water capability"
              },
              {
                icon: Zap,
                title: "Powerful Propulsion",
                description: "Mercury 115 Jet or Yamaha 50 waterjet engines for exceptional performance"
              },
              {
                icon: Compass,
                title: "Precision Control",
                description: "Advanced steering console with integrated navigation and safety systems"
              },
              {
                icon: Award,
                title: "Expedition Proven",
                description: "Trusted by rescue services and arctic expeditions worldwide"
              },
              {
                icon: TrendingUp,
                title: "Modular Design",
                description: "Customizable configurations for cargo, rescue, or recreational use"
              },
              {
                icon: Anchor,
                title: "Lightweight Frame",
                description: "Aluminum frame structure for easy transport and single-person deployment"
              }
            ].map((feature, idx) => (
              <Card key={idx} className="border-border hover:shadow-lg transition-shadow">
                <CardHeader>
                  <feature.icon className="w-10 h-10 text-primary mb-4" />
                  <CardTitle className="text-xl">{feature.title}</CardTitle>
                </CardHeader>
                <CardContent>
                  <p className="text-foreground/70">{feature.description}</p>
                </CardContent>
              </Card>
            ))}
          </div>
        </div>
      </section>

      {/* Technical Specifications */}
      <section id="specs" className="py-20 md:py-28 bg-slate-50">
        <div className="container">
          <h2 className="text-4xl md:text-5xl font-bold text-foreground mb-16 text-center">
            Technical Specifications
          </h2>

          <div className="grid md:grid-cols-2 gap-12 items-center">
            <div>
              <img 
                src="https://d2xsxph8kpxj0f.cloudfront.net/310519663120918801/cnzzc67KyJhjPXj2vRQfau/frigate-features-j43hR7AwQttmANdTrsiJbg.webp"
                alt="Internal Structure"
                className="w-full rounded-xl shadow-lg"
              />
            </div>
            
            <div className="space-y-6">
              <div>
                <h3 className="text-2xl font-bold text-foreground mb-4">Frame Construction</h3>
                <ul className="space-y-3">
                  <li className="flex gap-3">
                    <span className="text-primary font-bold">•</span>
                    <span className="text-foreground/80">Aluminum square profile frame with reinforced longerons</span>
                  </li>
                  <li className="flex gap-3">
                    <span className="text-primary font-bold">•</span>
                    <span className="text-foreground/80">Integrated cable routing through frame tubes</span>
                  </li>
                  <li className="flex gap-3">
                    <span className="text-primary font-bold">•</span>
                    <span className="text-foreground/80">Marideck covering for durability and aesthetics</span>
                  </li>
                </ul>
              </div>

              <div>
                <h3 className="text-2xl font-bold text-foreground mb-4">Fuel System</h3>
                <ul className="space-y-3">
                  <li className="flex gap-3">
                    <span className="text-primary font-bold">•</span>
                    <span className="text-foreground/80">50L fixed tank or dual 85L removable tanks</span>
                  </li>
                  <li className="flex gap-3">
                    <span className="text-primary font-bold">•</span>
                    <span className="text-foreground/80">Up to 255L total capacity (3x 85L configuration)</span>
                  </li>
                  <li className="flex gap-3">
                    <span className="text-primary font-bold">•</span>
                    <span className="text-foreground/80">Integrated into frame structure for optimal weight distribution</span>
                  </li>
                </ul>
              </div>

              <div>
                <h3 className="text-2xl font-bold text-foreground mb-4">Cockpit Features</h3>
                <ul className="space-y-3">
                  <li className="flex gap-3">
                    <span className="text-primary font-bold">•</span>
                    <span className="text-foreground/80">Vodnik-19 steering console with integrated instruments</span>
                  </li>
                  <li className="flex gap-3">
                    <span className="text-primary font-bold">•</span>
                    <span className="text-foreground/80">2+ meter cockpit width between balloons</span>
                  </li>
                  <li className="flex gap-3">
                    <span className="text-primary font-bold">•</span>
                    <span className="text-foreground/80">Slider-mounted pilot and passenger seats</span>
                  </li>
                </ul>
              </div>
            </div>
          </div>
        </div>
      </section>

      {/* Expedition Highlights */}
      <section id="expedition" className="py-20 md:py-28 bg-white">
        <div className="container">
          <h2 className="text-4xl md:text-5xl font-bold text-foreground mb-4 text-center">
            Expedition Proven
          </h2>
          <p className="text-lg text-foreground/60 text-center mb-16 max-w-2xl mx-auto">
            Frigate boats successfully completed the "Pole of Cold Connects Oceans" expedition, navigating extreme Siberian rivers
          </p>

          <div className="grid md:grid-cols-2 gap-12 items-center">
            <div className="space-y-6">
              <div className="bg-slate-50 p-6 rounded-xl border border-border">
                <h3 className="font-bold text-lg text-foreground mb-2">Mission Profile</h3>
                <p className="text-foreground/70">
                  480cm reinforced PVC models with armored high-pressure hulls and inflatable fenders, equipped with 50hp Yamaha waterjet engines
                </p>
              </div>

              <div className="bg-slate-50 p-6 rounded-xl border border-border">
                <h3 className="font-bold text-lg text-foreground mb-2">Performance</h3>
                <p className="text-foreground/70">
                  Carried over 1 tonne payload including crew, fuel, and cargo. Demonstrated superior shallow-water capability on rapids and rocky sections
                </p>
              </div>

              <div className="bg-slate-50 p-6 rounded-xl border border-border">
                <h3 className="font-bold text-lg text-foreground mb-2">Reliability</h3>
                <p className="text-foreground/70">
                  Proved exceptional maneuverability and speed in extreme conditions. Waterjet propulsion showed clear advantage over propeller-driven boats on shallow rapids
                </p>
              </div>
            </div>

            <div className="relative h-96">
              <img 
                src="https://d2xsxph8kpxj0f.cloudfront.net/310519663120918801/cnzzc67KyJhjPXj2vRQfau/frigate-expedition-eaUW8hVXRhfkp8ZSLVhCXX.webp"
                alt="Expedition in Arctic Waters"
                className="w-full h-full object-cover rounded-2xl shadow-lg"
              />
            </div>
          </div>
        </div>
      </section>

      {/* Comparison Section */}
      <section id="comparison" className="py-20 md:py-28 bg-slate-50">
        <div className="container">
          <h2 className="text-4xl md:text-5xl font-bold text-foreground mb-4 text-center">
            Frigate vs Hard-Hull Boats
          </h2>
          <p className="text-lg text-foreground/60 text-center mb-16 max-w-2xl mx-auto">
            Why PVC Frigate boats outperform traditional aluminum and plastic hulls
          </p>

          <div className="overflow-x-auto">
            <table className="w-full text-sm md:text-base">
              <thead>
                <tr className="border-b-2 border-border">
                  <th className="text-left py-4 px-4 font-bold text-foreground">Feature</th>
                  <th className="text-left py-4 px-4 font-bold text-primary">Frigate Jet (PVX)</th>
                  <th className="text-left py-4 px-4 font-bold text-foreground/60">Hard-Hull Boats</th>
                </tr>
              </thead>
              <tbody>
                {[
                  {
                    feature: "Shallow Water",
                    frigate: "Exceptional - wet rocks & extreme shallow",
                    hardHull: "Limited - risk of damage"
                  },
                  {
                    feature: "Impact Resistance",
                    frigate: "Amortizing - field repairable",
                    hardHull: "Rigid - difficult repairs"
                  },
                  {
                    feature: "Weight",
                    frigate: "Lightweight - easy deployment",
                    hardHull: "Heavy - requires infrastructure"
                  },
                  {
                    feature: "Comfort",
                    frigate: "Good - spacious cockpit",
                    hardHull: "Excellent - more interior space"
                  },
                  {
                    feature: "Durability",
                    frigate: "Medium - UV/wear maintenance",
                    hardHull: "Excellent - decades lifespan"
                  },
                  {
                    feature: "Cost",
                    frigate: "Affordable",
                    hardHull: "Premium pricing"
                  }
                ].map((row, idx) => (
                  <tr key={idx} className="border-b border-border hover:bg-white/50 transition">
                    <td className="py-4 px-4 font-semibold text-foreground">{row.feature}</td>
                    <td className="py-4 px-4 text-primary">{row.frigate}</td>
                    <td className="py-4 px-4 text-foreground/70">{row.hardHull}</td>
                  </tr>
                ))}
              </tbody>
            </table>
          </div>

          <div className="grid md:grid-cols-2 gap-8 mt-16">
            <Card className="border-primary/20 bg-primary/5">
              <CardHeader>
                <CardTitle className="text-primary">Frigate Advantages</CardTitle>
              </CardHeader>
              <CardContent className="space-y-2">
                <p className="text-sm text-foreground/80">✓ Extreme shallow-water capability</p>
                <p className="text-sm text-foreground/80">✓ Field-repairable damage</p>
                <p className="text-sm text-foreground/80">✓ Single-person deployment</p>
                <p className="text-sm text-foreground/80">✓ Expedition-proven reliability</p>
                <p className="text-sm text-foreground/80">✓ Cost-effective solution</p>
              </CardContent>
            </Card>

            <Card className="border-border">
              <CardHeader>
                <CardTitle>Hard-Hull Advantages</CardTitle>
              </CardHeader>
              <CardContent className="space-y-2">
                <p className="text-sm text-foreground/80">✓ Superior comfort and space</p>
                <p className="text-sm text-foreground/80">✓ Excellent seaworthiness</p>
                <p className="text-sm text-foreground/80">✓ Minimal maintenance</p>
                <p className="text-sm text-foreground/80">✓ Long-term durability</p>
                <p className="text-sm text-foreground/80">✓ Stable in rough conditions</p>
              </CardContent>
            </Card>
          </div>
        </div>
      </section>

      {/* Models Section */}
      <section className="py-20 md:py-28 bg-white">
        <div className="container">
          <h2 className="text-4xl md:text-5xl font-bold text-foreground mb-4 text-center">
            Our Models
          </h2>
          <p className="text-lg text-foreground/60 text-center mb-16 max-w-2xl mx-auto">
            Choose the perfect Frigate Jet model for your needs
          </p>
        </div>
      </section>
    </div>
  );
}
