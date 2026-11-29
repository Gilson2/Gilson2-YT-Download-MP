import os
from pytubefix import YouTube, Playlist
import moviepy.editor as mp
from flask import Flask, send_file, request, jsonify, session, redirect, url_for, render_template, flash, send_file
import sys
import logging
#logica do download
import os
import requests
from io import BytesIO
from pytubefix import YouTube
import moviepy.editor as mp
from PIL import Image, ImageOps
import eyed3
from urllib.error import URLError
from urllib.parse import unquote
import socket
import logging
import re
import webview
import threading
import io  
import time
from pytubefix.cli import on_progress
from eyed3 import id3
from pytubefix import Playlist
from pytubefix.cli import on_progress
import traceback
import ffmpeg

if getattr(sys, 'frozen', False):
    # inicializar interfc
    sys.stdout = open(os.devnull, 'w')
    sys.stderr = open(os.devnull, 'w')
else:
    # verificar buffer - cmd ou não, verificar erro de encoding
    sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8', errors='replace')
    sys.stderr = io.TextIOWrapper(sys.stderr.buffer, encoding='utf-8', errors='replace')

# Config de rodagem
app = Flask(__name__)


PASTADEDOWN = './musicas'
os.makedirs(PASTADEDOWN, exist_ok=True)
app.secret_key = 'ytdown'  


@app.route('/musica/<musica>')
def tela_down(musica):
    caminho_music = os.path.abspath(os.path.join(PASTADEDOWN, musica))
    if os.path.exists(caminho_music):
        return send_file(caminho_music, as_attachment=True)
    else:
      return "Arquivo não encontrado no servidor", 404


@app.route("/")
def index():
    ultima_musica = session.get('ultima_musica')
    session.pop('ultima_musica', None)
    return render_template('index.html', ultima_musica=ultima_musica)
#donwload

def formatar_texto(texto):
    try:
        return texto.encode('ascii', 'ignore').decode('ascii')
    except:
        return "'texto inválido'"

def Extrair_filmes(url, PASTADEDOWN):
    yt = YouTube(url, use_oauth=False)
    print(yt.title)
    if url:
        ys = yt.streams.filter(adaptive=True, file_extension='mp4', type='video').order_by('resolution').desc().first()
        ys_audio = yt.streams.filter(adaptive=True, file_extension='mp4', type='audio').order_by('abr').desc().first()
        video_file = ys.download(output_path=PASTADEDOWN, filename='video_temp.mp4')
        audio_file = ys_audio.download(output_path=PASTADEDOWN, filename='audio_temp.mp4')

        output_path = os.path.join(PASTADEDOWN, 'saida_final.mp4')

        input_video = ffmpeg.input(video_file)
        input_audio = ffmpeg.input(audio_file)
        ffmpeg.output(input_video, input_audio, output_path, vcodec='copy', acodec='aac').run(overwrite_output=True)


        os.remove(video_file)
        os.remove(audio_file)
        return output_path

    else:
        return None
def extrator_de_Videos(url, PASTADEDOWN, formato):
##CORRIIRIIRRCORRIIRIIRRCORRIIRIIRRCORRIIRIIRRCORRIIRIIRRCORRIIRIIRRCORRIIRIIRRCORRIIRIIRRCORRIIRIIRRCORRIIRIIRRCORRIIRIIRRCORRIIRIIRRCORRIIRIIRRCORRIIRIIRRCORRIIRIIRR
    try:
        yt = YouTube(url, use_oauth=False)
        video = yt.streams.filter(only_audio=True).order_by('abr').desc().first()
        out_file = video.download(output_path=PASTADEDOWN)
        new_file = "f{base}.{formato.lower()}"
        base, ext = os.path.splitext(out_file)
        print("PASS FORM COLET")
        if url.startswith('https://www.youtube.com/watch?v=') or url.startswith('https://youtube.com/watch?v=') or url.startswith('https://music.youtube.com/watch?v=') or url.startswith('https://youtu.be/') or url.startswith('https://www.youtu.be/'):
            if formato == 'MP3':
                new_file = base + '.mp3'
                clip = mp.AudioFileClip(out_file)
                clip.write_audiofile(new_file, bitrate="160k")
                clip.close()
                print("PASS FORM")

            elif formato == 'WAV':
                new_file = base + '.wav'
                clip = mp.AudioFileClip(out_file)
                clip.write_audiofile(new_file, bitrate="160k")
                clip.close()
            ##elif formato == 'MP4':
            #    new_file = base + '.MP4'
        #     clip = mp.AudioFileClip(out_file)
            #    clip.write_audiofile(new_file, bitrate="160k")
            ##    clip.close()    
                print("PASS FORM")
            elif formato == 'MP3 +':
                print(out_file)
                print(os.path.exists(out_file))
                new_file = base + '.mp3'
                clip = mp.AudioFileClip(out_file)
                clip.write_audiofile(new_file, bitrate="256K")
                clip.close()
                
                print("PASS MP3 TOPADO")
            try:
                thumbnail_url = yt.thumbnail_url
                response = requests.get(thumbnail_url)
                
                if response.status_code == 200:
                    img = Image.open(BytesIO(response.content))
                    img_path = base + '.jpg'

                    audiofile = eyed3.load(new_file)

                    if audiofile.tag is None:
                        audiofile.initTag() 
                    
                    titulo_formt = formatar_texto(yt.title)
                    autor_formt = formatar_texto(yt.author)

                    audiofile.tag.title = titulo_formt
                    audiofile.tag.artist = autor_formt

                    
                    audiofile.tag.images.set(3, response.content, "image/jpeg", u"cover")

                    audiofile.tag.save(version=eyed3.id3.ID3_V2_3)

                    #os.remove(img_path)
                    os.remove(out_file)
                else:
                    raise Exception(f"Erro ao baixar a thumbnail: Código de status {response.status_code}")
            except Exception as e:
                traceback.print_exc()
            # Remover Temp
            return new_file
    except URLError as e:
        print(f"Erro ao baixar: {e}")
        return None
#EM PLAYLIST EM TESTE

@app.route('/baixar', methods=['POST'])
def baixar_musica():
    if request.method == 'POST':        
        data = request.form
        url = data.get('url')
        formato = data.get('formato')
        print(url)
        print(formato)
        arquivo = extrator_de_Videos(url, PASTADEDOWN, formato)
        print(url)
        print(formato)
        print(arquivo)
        if not url or not formato:
            return jsonify({'mensagem': 'dados invalidos'}), 400

        if arquivo and os.path.exists(arquivo):
            nome_arquivo = os.path.basename(arquivo)
            session['ultima_musica'] = nome_arquivo
            print('')
            return redirect(url_for('index', musica = nome_arquivo)) 
        
        else:
            return jsonify({'mensagem': 'erro ao baixar'}), 500
@app.route('/baixar_video', methods=['POST'])
def baixar_filmes():
    if request.method == 'POST':
        data = request.form
        url = data.get('url')
        if not url:
            return jsonify({'Não foi possivel baixar a musica'}), 400
        print (url)

        arquivo = Extrair_filmes(url, PASTADEDOWN)
        if arquivo and os.path.exists(arquivo):
            nome_arquivo = os.path.basename(arquivo)
            session['ultima_musica'] = nome_arquivo
            return redirect(url_for ('index'))
        
        if not arquivo or not os.path.exists(arquivo):
            return jsonify({'mensagem': 'erro ao baixar'}), 500


@app.route('/baixar_playlist', methods=['POST'])
def baixar_playlist():
    url = request.form.get('url')
    print(url)

    p = Playlist(url)
    if url.startswith('https://www.youtube.com/playlist?list=') or url.startswith('https://youtube.com/playlist?list=') or url.startswith('https://music.youtube.com/playlist?list='):
        for video_url in p.video_urls:
            try:
                extrator_de_Videos(video_url, PASTADEDOWN, 'MP3')

            except Exception as e:
                print(f"Erro ao baixar {video_url}: {e}")

    else:
        return jsonify({'mensagem': 'URL de playlist inválida. Por favor, insira uma URL de playlist do YouTube válida.'}), 400

    return redirect(url_for ('index'))

@app.route('/listagem_musicas', methods= ["GET"])
def listagem():
    musicas = os.listdir(PASTADEDOWN)
    audios = [musica for musica in musicas if musica.lower().endswith(('.mp3', '.wav', '.mp4'))]
    return render_template('lista_de_musicas.html', musicas=musicas, audios=audios, ultima_musica=session.get('ultima_musica'))



def start_flask():
    app.run(debug=True, host="0.0.0.0", port=5000, use_reloader=False)

#def on_closing():
    #return webview.windows[0].create_confirmation_dialog(
        #title='Encerrar',
       # message='Deseja realmente sair?',
      #  confirm_text='Sair',
     #   cancel_text='Cancelar'
    #) NÃO FUNCIONA#

if __name__ == "__main__":
    flask_thead = threading.Thread(target=start_flask)
    flask_thead.daemon = True
    flask_thead.start()
    time.sleep(5)  
    window = webview.create_window( 'Android YT Downloader', 'http://localhost:5000', width=800, height=710, resizable=False)
    
    #window.events.closing += on_closing
    webview.start()
    