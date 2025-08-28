'use client';

import { GoogleLogin } from '@react-oauth/google';
import { useUser } from '../contexts/UserContext';

const GoogleSignIn: React.FC = () => {
  const { signIn } = useUser();

  return (
    <GoogleLogin
      onSuccess={(credentialResponse) => {
        signIn(credentialResponse);
      }}
      onError={() => {
        console.log('Login Failed');
      }}
    />
  );
};

export default GoogleSignIn;
