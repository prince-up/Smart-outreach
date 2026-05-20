import React from 'react';
import { Navigate } from 'react-router-dom';
import { useAuth } from './AuthContext';

export const ProtectedRoute = ({ children }) => {
  const { user, isLoading } = useAuth();

  if (isLoading) {
    return (
      <div className="flex items-center justify-center h-screen bg-dark">
        <div className="animate-spin">
          <div className="h-12 w-12 border-4 border-blue-600 border-t-blue-400 rounded-full"></div>
        </div>
      </div>
    );
  }

  return user ? children : <Navigate to="/login" />;
};
