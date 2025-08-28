"use client";

import React, { createContext, useContext, useState, useEffect } from 'react';
import { getOrCreateDeviceId } from '../utils/uuid';
import Cookies from 'js-cookie';
// Remove the incorrect type declaration for js-cookie
// Instead, we'll use the types provided by @types/js-cookie

interface UserContextType {
  deviceId: string;
  googleId: string | null;
  signIn: (credentialResponse: any) => void;
  signOut: () => void;
}

const UserContext = createContext<UserContextType | undefined>(undefined);

export const UserProvider: React.FC<{ children: React.ReactNode }> = ({ children }) => {
  const [deviceId, setDeviceId] = useState('');
  const [googleId, setGoogleId] = useState<string | null>(null);

  useEffect(() => {
    setDeviceId(getOrCreateDeviceId());
    const storedGoogleId = Cookies.get('googleId');
    if (storedGoogleId) {
      setGoogleId(storedGoogleId);
    }
  }, []);

  const signIn = (credentialResponse: any) => {
    // Here you would typically verify the credential with your backend
    // For this example, we'll just store the Google ID
    const googleId = credentialResponse.clientId;
    setGoogleId(googleId);
    Cookies.set('googleId', googleId, { expires: 7 });
  };

  const signOut = () => {
    setGoogleId(null);
    Cookies.remove('googleId');
  };

  return (
    <UserContext.Provider value={{ deviceId, googleId, signIn, signOut }}>
      {children}
    </UserContext.Provider>
  );
};

export const useUser = () => {
  const context = useContext(UserContext);
  if (context === undefined) {
    throw new Error('useUser must be used within a UserProvider');
  }
  return context;
};
