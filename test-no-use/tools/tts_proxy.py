"""Run core/tts/tts_zh.py with edge-tts trusting an extra CA bundle (a TLS-inspecting proxy).
usage: python tts_proxy.py <lib>/core/tts/tts_zh.py <args…>   (CA file from SSL_CERT_FILE)"""
import os, ssl, sys, runpy
ca = os.environ.get('SSL_CERT_FILE')
if ca:
    import edge_tts.network as n, edge_tts.communicate as c
    ctx = ssl.create_default_context(cafile=ca)
    n.SSL_CTX = ctx
    if hasattr(c, 'SSL_CTX'): c.SSL_CTX = ctx
    for m in list(sys.modules.values()):
        if getattr(m, '__name__', '').startswith('edge_tts') and hasattr(m, 'SSL_CTX'): m.SSL_CTX = ctx
script = sys.argv[1]; sys.argv = sys.argv[1:]
runpy.run_path(script, run_name='__main__')
