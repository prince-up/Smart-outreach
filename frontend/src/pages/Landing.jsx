import React from 'react';
import { useNavigate } from 'react-router-dom';
import { Zap, Mail, BarChart3, Lock } from 'lucide-react';

export const Landing = () => {
  const navigate = useNavigate();

  return (
    <div className="min-h-screen bg-gradient-to-br from-dark via-slate-900 to-slate-800">
      {/* Navigation */}
      <nav className="border-b border-slate-700 bg-dark/80 backdrop-blur">
        <div className="max-w-6xl mx-auto px-4 py-4 flex items-center justify-between">
          <h1 className="text-2xl font-bold gradient-text">ReachIQ</h1>
          <div className="flex gap-4">
            <button
              onClick={() => navigate('/login')}
              className="px-6 py-2 text-slate-300 hover:text-white"
            >
              Sign In
            </button>
            <button
              onClick={() => navigate('/register')}
              className="btn-primary"
            >
              Get Started
            </button>
          </div>
        </div>
      </nav>

      {/* Hero */}
      <section className="max-w-6xl mx-auto px-4 py-24 text-center">
        <h2 className="text-5xl md:text-7xl font-bold mb-6">
          Smart <span className="gradient-text">Outreach</span>. Better <span className="gradient-text">Opportunities</span>.
        </h2>
        <p className="text-xl text-slate-400 max-w-2xl mx-auto mb-8">
          AI-powered bulk email automation for job seekers. Send personalized outreach emails to hundreds of HRs in minutes with scheduling, templates, and detailed analytics.
        </p>
        <div className="flex gap-4 justify-center">
          <button
            onClick={() => navigate('/register')}
            className="btn-primary"
          >
            Start Free Trial
          </button>
          <button className="btn-secondary">
            Watch Demo
          </button>
        </div>
      </section>

      {/* Features */}
      <section className="max-w-6xl mx-auto px-4 py-24">
        <h3 className="text-3xl font-bold text-center mb-16">Powerful Features</h3>
        <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-4 gap-6">
          {[
            { icon: Zap, title: 'AI Email Generation', desc: 'Generate professional outreach emails instantly' },
            { icon: Mail, title: 'Bulk Sending', desc: 'Send personalized emails to hundreds of HRs' },
            { icon: BarChart3, title: 'Analytics', desc: 'Track opens, clicks, and responses' },
            { icon: Lock, title: 'Secure & Safe', desc: 'Enterprise-grade security for your data' }
          ].map((feature, i) => {
            const Icon = feature.icon;
            return (
              <div key={i} className="card-dark p-6 rounded-lg">
                <Icon className="text-blue-400 mb-4" size={32} />
                <h4 className="font-bold mb-2">{feature.title}</h4>
                <p className="text-slate-400 text-sm">{feature.desc}</p>
              </div>
            );
          })}
        </div>
      </section>

      {/* CTA */}
      <section className="bg-gradient-to-r from-blue-600 to-purple-600 py-16">
        <div className="max-w-3xl mx-auto text-center px-4">
          <h3 className="text-3xl font-bold mb-4">Ready to Transform Your Outreach?</h3>
          <p className="text-lg mb-8 text-blue-100">
            Join hundreds of job seekers finding better opportunities
          </p>
          <button
            onClick={() => navigate('/register')}
            className="bg-white text-blue-600 px-8 py-3 rounded-lg font-bold hover:bg-slate-100"
          >
            Get Started Now
          </button>
        </div>
      </section>
    </div>
  );
};
