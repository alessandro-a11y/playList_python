import os
import yt_dlp
from yt_dlp.utils import DownloadError

DESTINO_RAIZ = r"C:\Users\55879\OneDrive\Desktop"

def sanitize_foldername(name):
    invalid_chars = '<>:"/\\|?*'
    for char in invalid_chars:
        name = name.replace(char, '')
    return name.strip()[:100]

def get_playlist_title(playlist_url):
    ydl_opts_info = {
        'extract_flat': True,
        'quiet': True,
        'force_generic_extractor': True,
    }
    try:
        with yt_dlp.YoutubeDL(ydl_opts_info) as ydl:
            info = ydl.extract_info(playlist_url, download=False)
            return info.get('title', 'Playlist_Desconhecida')
    except Exception:
        return 'Playlist_Desconhecida'

def download_playlist_mp3(playlist_url):
    titulo_playlist = get_playlist_title(playlist_url)
    nome_pasta_sanitizado = sanitize_foldername(titulo_playlist)
    PASTA_FINAL = os.path.join(DESTINO_RAIZ, nome_pasta_sanitizado)
    os.makedirs(PASTA_FINAL, exist_ok=True)

    ydl_opts = {
        'format': 'bestaudio/best',
        'postprocessors': [{
            'key': 'FFmpegExtractAudio',
            'preferredcodec': 'mp3',
            'preferredquality': '192',
        }],
        'outtmpl': os.path.join(PASTA_FINAL, '%(title)s.%(ext)s'),
        'ignoreerrors': True,
        'skip_unavailable_fragments': True,
        'youtube_include_dash_manifest': False,
        'youtube_include_hls_manifest': False,
        'extractor_args': {'youtube': {'player_client': ['android']}},
        'quiet': False,
        'no_warnings': True,
    }

    try:
        print("-" * 50)
        print(f"Processando playlist: '{titulo_playlist}'")
        print(f"Arquivos MP3 serão salvos em: {PASTA_FINAL}")
        print("-" * 50)

        with yt_dlp.YoutubeDL(ydl_opts) as ydl:
            ydl.download([playlist_url])

        print("Download e conversão concluídos.")

    except DownloadError:
        print(f"[AVISO] O processo terminou. Verifique {PASTA_FINAL}.")

    except Exception as e:
        print(f"Erro fatal inesperado: {str(e)}")

def main():
    playlist_url = input("Cole a URL da playlist do YouTube: ").strip()
    if not playlist_url:
        print("URL inválida!")
        return
    download_playlist_mp3(playlist_url)

if __name__ == "__main__":
    main()
