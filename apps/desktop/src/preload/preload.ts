import { contextBridge } from 'electron';

contextBridge.exposeInMainWorld('docuforge', {
  platform: process.platform,
});
