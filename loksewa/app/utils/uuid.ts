import { v4 as uuidv4 } from 'uuid';

export function getOrCreateDeviceId(): string {
  if (typeof window !== 'undefined') {
    let deviceId = localStorage.getItem('deviceId');
    if (!deviceId) {
      deviceId = uuidv4();
      localStorage.setItem('deviceId', deviceId);
    }
    return deviceId;
  }
  return '';
}
