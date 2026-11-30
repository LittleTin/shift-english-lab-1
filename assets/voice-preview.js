// Voice preview: starting one sample pauses any other sample that is playing.
// Kept in its own file so the page can use a script-src 'self' Content Security Policy.
document.addEventListener('play',event=>{if(event.target instanceof HTMLAudioElement)for(const player of document.querySelectorAll('audio'))if(player!==event.target&&!player.paused)player.pause()},true);
