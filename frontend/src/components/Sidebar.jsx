import React, { useState } from 'react';
import { Menu, X, LogOut, Settings, Home } from 'lucide-react';
import { useAuth } from '../context/AuthContext';
import { useNavigate, useLocation } from 'react-router-dom';

export const Sidebar = ({ isOpen, setIsOpen }) => {
  const { user, logout } = useAuth();
  const navigate = useNavigate();
  const location = useLocation();

  const menuItems = [
    { path: '/dashboard', label: 'Dashboard', icon: Home },
    { path: '/contacts', label: 'HR Contacts', icon: 'Users' },
    { path: '/compose', label: 'Compose Email', icon: 'Mail' },
    { path: '/templates', label: 'Templates', icon: 'FileText' },
    { path: '/analytics', label: 'Analytics', icon: 'BarChart3' },
  ];

  const handleLogout = () => {
    logout();
    navigate('/login');
  };

  return (
    <>
      {/* Mobile overlay */}
      {isOpen && (
        <div 
          className="fixed inset-0 bg-black/50 z-30 lg:hidden"
          onClick={() => setIsOpen(false)}
        />
      )}

      {/* Sidebar */}
      <aside className={`fixed left-0 top-0 h-screen w-64 bg-slate-900 border-r border-slate-700 z-40 transform transition-transform duration-300 ${isOpen ? 'translate-x-0' : '-translate-x-full lg:translate-x-0'}`}>
        <div className="p-6 border-b border-slate-700">
          <h1 className="text-2xl font-bold gradient-text">ReachIQ</h1>
          <p className="text-sm text-slate-400">Smart Outreach</p>
        </div>

        <nav className="p-6 space-y-4">
          {menuItems.map((item) => (
            <button
              key={item.path}
              onClick={() => {
                navigate(item.path);
                setIsOpen(false);
              }}
              className={`w-full text-left px-4 py-3 rounded-lg transition ${
                location.pathname === item.path
                  ? 'bg-blue-600 text-white'
                  : 'text-slate-300 hover:bg-slate-800'
              }`}
            >
              {item.label}
            </button>
          ))}
        </nav>

        <div className="absolute bottom-6 left-6 right-6 space-y-2">
          <button
            onClick={() => navigate('/settings')}
            className="w-full px-4 py-2 text-left rounded-lg text-slate-300 hover:bg-slate-800 flex items-center gap-2"
          >
            <Settings size={18} /> Settings
          </button>
          <button
            onClick={handleLogout}
            className="w-full px-4 py-2 text-left rounded-lg text-red-400 hover:bg-red-900/20 flex items-center gap-2"
          >
            <LogOut size={18} /> Logout
          </button>
        </div>
      </aside>

      {/* Mobile menu button */}
      <button
        onClick={() => setIsOpen(!isOpen)}
        className="fixed top-4 left-4 z-50 lg:hidden p-2 bg-slate-800 rounded-lg text-white"
      >
        {isOpen ? <X size={24} /> : <Menu size={24} />}
      </button>
    </>
  );
};
