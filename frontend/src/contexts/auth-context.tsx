/**
 * Frontend authentication context/provider for session management
 * This provides a React context for managing authentication state across the app
 */
'use client';

import { createContext, useContext, ReactNode, useEffect, useState } from 'react';
import { useSession, signIn, signOut, signUp } from '@/lib/auth';

// Define the authentication context type
interface User {
  id: string;
  email: string;
  name?: string;
  image?: string | null;
}

interface AuthContextType {
  user: User | null;
  status: 'loading' | 'authenticated' | 'unauthenticated';
  isLoading: boolean;
  signIn: (credentials: { email: string; password: string }) => Promise<void>;
  signOut: () => Promise<void>;
  signUp: (userData: { email: string; name: string; password: string }) => Promise<void>;
}

// Create the authentication context
const AuthContext = createContext<AuthContextType | undefined>(undefined);

// AuthProvider component
interface AuthProviderProps {
  children: ReactNode;
}

export const AuthProvider = ({ children }: AuthProviderProps) => {
  const { data: session, isPending } = useSession();

  // Extract user information from session and map to our User type
  const user: User | null = session?.user ? {
    id: session.user.id,
    email: session.user.email,
    name: session.user.name,
    image: session.user.image,
  } : null;
  const [isLoading, setIsLoading] = useState(true);

  // Determine authentication status
  const status: 'loading' | 'authenticated' | 'unauthenticated' = isPending ? 'loading' : session ? 'authenticated' : 'unauthenticated';

  // Update loading state
  useEffect(() => {
    if (!isPending) {
      setIsLoading(false);
    }
  }, [isPending]);

  // Define sign in function
  const signInHandler = async (credentials: { email: string; password: string }) => {
    setIsLoading(true);
    try {
      await signIn.email(credentials);
    } finally {
      setIsLoading(false);
    }
  };

  // Define sign out function
  const signOutHandler = async () => {
    setIsLoading(true);
    try {
      await signOut();
    } finally {
      setIsLoading(false);
    }
  };

  // Define sign up function
  const signUpHandler = async (userData: { email: string; name: string; password: string }) => {
    setIsLoading(true);
    try {
      await signUp.email(userData);
    } finally {
      setIsLoading(false);
    }
  };

  // Provide the auth context value
  const value = {
    user,
    status,
    isLoading,
    signIn: signInHandler,
    signOut: signOutHandler,
    signUp: signUpHandler,
  };

  return <AuthContext.Provider value={value}>{children}</AuthContext.Provider>;
};

// Custom hook to use the auth context
export const useAuth = () => {
  const context = useContext(AuthContext);
  if (context === undefined) {
    throw new Error('useAuth must be used within an AuthProvider');
  }
  return context;
};
