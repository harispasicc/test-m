// Povezuje igru s Androidom: dugme "Podijeli" i tipka za nazad.
import { Capacitor } from '@capacitor/core';
import { App } from '@capacitor/app';
import { Share } from '@capacitor/share';
import { Filesystem, Directory } from '@capacitor/filesystem';

if (Capacitor.isNativePlatform()) {
  window.Native = {
    async share(dataUrl, text) {
      const { uri } = await Filesystem.writeFile({ path: 'muljator.png', data: dataUrl.split(',')[1], directory: Directory.Cache });
      try { await Share.share({ text, files: [uri] }); } catch (e) { /* korisnik je zatvorio meni */ }
    }
  };
  App.addListener('backButton', () => { if (window.goBack && !window.goBack()) App.exitApp(); });
}
