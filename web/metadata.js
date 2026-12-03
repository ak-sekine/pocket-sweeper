(() => {
  const metadata = document.getElementById('build-metadata');
  const error = document.getElementById('build-error');
  fetch('./build-info.json', { cache: 'no-store' })
    .then(response => { if (!response.ok) throw new Error(`metadata HTTP ${response.status}`); return response.json(); })
    .then(info => {
      metadata.textContent = `Development Build · source ${info.source_sha} · built ${info.build_utc} · ROM ${info.rom_sha256}`;
    })
    .catch(reason => { metadata.textContent = 'Development Build · build metadata unavailable'; console.error(reason); });
  window.addEventListener('error', event => {
    if (event.error) { error.hidden = false; error.textContent = `Pocket Sweeper failed to start:\n${event.error.message}`; }
  });
})();
