const CDN = 'https://cdn.jsdelivr.net/npm/@n8n/chat@2.7.4/dist';

function loadStylesheet(href) {
  return new Promise((resolve, reject) => {
    const link = document.createElement('link');
    link.rel = 'stylesheet';
    link.href = href;
    link.onload = resolve;
    link.onerror = () => reject(new Error('Could not load ' + href));
    document.head.append(link);
  });
}

async function init() {
  if (document.getElementById('n8n-chat')) return;
  const container = document.createElement('div');
  container.id = 'n8n-chat';
  try {
    const styles = loadStylesheet(CDN + '/style.css').then(() => loadStylesheet('/assets/chat.css?v=chat-20261230.2'));
    const [{ createChat }] = await Promise.all([
      import(/* @vite-ignore */ 'https://cdn.jsdelivr.net/npm/@n8n/chat@2.7.4/dist/chat.bundle.es.js'),
      styles
    ]);
    document.body.append(container);
    createChat({
      webhookUrl: 'https://concierge-squint-jingle.ngrok-free.dev/webhook/18c43d7e-0b32-4afa-b86f-2735ce1f7dcf/chat',
      target: '#n8n-chat',
      mode: 'window',
      loadPreviousSession: false,
      allowFileUploads: false,
      enableStreaming: false,
      initialMessages: [
        "Hi! I'm Wholewren's AI assistant. Ask me about our websites, marketing and automation services, or how to get a quote.",
        'This chat is answered by AI. Please don’t share passwords or sensitive personal information.'
      ],
      i18n: {
        en: {
          title: 'Chat with Wholewren',
          subtitle: 'AI assistant',
          inputPlaceholder: 'Ask about our services…'
        }
      }
    });
  } catch (error) {
    container.remove();
    console.warn('Wholewren chat could not be loaded.', error);
  }
}

if (document.readyState === 'complete') {
  init();
} else {
  window.addEventListener('load', init, { once: true });
}
