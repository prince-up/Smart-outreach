import React from 'react';
import { useState } from 'react';
import { Sidebar } from './Sidebar';

export const MainLayout = ({ children }) => {
  const [sidebarOpen, setSidebarOpen] = useState(false);

  return (
    <div className="flex min-h-screen bg-dark text-white">
      <Sidebar isOpen={sidebarOpen} setIsOpen={setSidebarOpen} />
      <main className="flex-1 lg:ml-64 p-4 md:p-8">
        <div className="max-w-7xl">
          {children}
        </div>
      </main>
    </div>
  );
};
