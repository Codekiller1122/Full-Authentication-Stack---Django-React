import React, {useState} from 'react';
import axios from 'axios';
export default function AuthDemo(){
  const [email,setEmail]=useState('');
  const [password,setPassword]=useState('');
  const [message,setMessage]=useState('');
  async function register(){
    try{
      await axios.post('/api/auth/registration/', {username: email.split('@')[0], email, password1: password, password2: password});
      setMessage('Registered - check email for verification (if configured).');
    }catch(e){ setMessage('Registration failed'); console.error(e); }
  }
  async function loginSession(){
    try{
      await axios.post('/api/auth/login/', {username: email.split('@')[0], password});
      setMessage('Logged in via session.'); 
    }catch(e){ setMessage('Session login failed'); }
  }
  async function loginJWT(){
    try{
      const res = await axios.post('/api/auth/token/login/', {email, password});
      // dj-rest-auth token login returns key; in real setup use simplejwt endpoints
      setMessage('Token login: ' + JSON.stringify(res.data));
    }catch(e){ setMessage('JWT login failed'); }
  }
  async function sendMagic(){
    try{
      await axios.post('/api/accounts/magic/send/', {email});
      setMessage('Magic link sent to email.');
    }catch(e){ setMessage('Magic link failed'); }
  }
  return (<div>
    <div><input placeholder='email' value={email} onChange={e=>setEmail(e.target.value)} /></div>
    <div><input placeholder='password' type='password' value={password} onChange={e=>setPassword(e.target.value)} /></div>
    <div style={{marginTop:8}}>
      <button onClick={register}>Register</button>
      <button onClick={loginSession}>Login (Session)</button>
      <button onClick={loginJWT}>Login (Token)</button>
      <button onClick={sendMagic}>Send Magic Link</button>
    </div>
    <div style={{marginTop:12, color:'green'}}>{message}</div>
    <hr/>
    <h3>Other flows</h3>
    <ul>
      <li>Social OAuth buttons (Google/Facebook) - handled by backend - links not implemented in UI demo</li>
      <li>2FA TOTP setup & verify - backend placeholders available</li>
      <li>Password reset & email verification via dj-rest-auth/allauth</li>
    </ul>
  </div>);
}
