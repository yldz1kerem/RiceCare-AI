import base64
from pathlib import Path
import webview
from prediction import decode, predict

class API:
    def analyze(self, encoded):
        try:
            if not isinstance(encoded, str) or len(encoded) > 28_000_000:
                raise ValueError('Fotoğraf en fazla 20 MB olabilir.')
            raw = base64.b64decode(encoded, validate=True)
            return {'ok': True, 'result': predict(decode(raw))}
        except FileNotFoundError:
            return {'ok': False, 'error': 'experiment klasöründeki model ve JSON dosyalarını kontrol edin.'}
        except Exception as exc:
            return {'ok': False, 'error': str(exc)}

if __name__ == '__main__':
    html = Path(__file__).with_name('index.html').read_text(encoding='utf-8')
    webview.create_window('RiceCare', html=html, js_api=API(), width=1000, height=760, min_size=(380, 500))
    webview.start(http_server=False)
