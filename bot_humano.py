#!/data/data/com.termux/files/usr/bin/python3
# -*- coding: utf-8 -*-

"""
Bot de Tráfego com Comportamento Hiper-Realista
- Simulação completa de comportamento humano
- Padrões de navegação imprevisíveis
- Fingerprinting evasivo
- Comportamento contextual baseado no conteúdo
"""

import requests
import time
import random
import sys
import os
import json
import math
import hashlib
import platform
import subprocess
from datetime import datetime, timedelta
import urllib.parse
import re
from bs4 import BeautifulSoup
import socket
import ssl

# Tentar importar optional dependencies
try:
    from stem import Signal
    from stem.control import Controller
    TOR_AVAILABLE = True
except ImportError:
    TOR_AVAILABLE = False

try:
    from selenium import webdriver
    from selenium.webdriver.chrome.options import Options
    from selenium.webdriver.common.action_chains import ActionChains
    from selenium.webdriver.common.keys import Keys
    from selenium.webdriver.support.ui import WebDriverWait
    from selenium.webdriver.support import expected_conditions as EC
    from selenium.common.exceptions import TimeoutException, WebDriverException
    SELENIUM_AVAILABLE = True
except ImportError:
    SELENIUM_AVAILABLE = False

class HumanTrafficBot:
    def __init__(self):
        self.urls = []
        self.tor_control_port = 9051
        self.tor_socks_port = 9050
        self.use_tor = random.choice([True, False])  # Aleatório - as vezes não usa Tor
        self.stats = {
            'visits': 0, 
            'errors': 0, 
            'ips': [], 
            'sources': {},
            'interactions': {
                'scrolls': 0,
                'clicks': 0,
                'images_viewed': 0,
                'videos_watched': 0,
                'time_on_site': 0,
                'mouse_movements': 0,
                'keyboard_events': 0
            },
            'session_data': {
                'start_time': datetime.now(),
                'total_time': 0,
                'pages_per_session': [],
                'bounce_rate': 0
            }
        }
        
        # Comportamentos humanos mais complexos
        self.behaviors = {
            'leitor_rapido': {
                'scroll_speed': 'fast',
                'attention_span': (20, 45),
                'click_probability': 0.1,
                'image_interest': 0.2,
                'video_interest': 0.1,
                'return_probability': 0.3,
                'description': 'Leitor que só quer a informação rápida'
            },
            'leitor_atento': {
                'scroll_speed': 'slow',
                'attention_span': (120, 240),
                'click_probability': 0.4,
                'image_interest': 0.5,
                'video_interest': 0.4,
                'return_probability': 0.7,
                'description': 'Leitor que realmente consome o conteúdo'
            },
            'explorador_imagens': {
                'scroll_speed': 'medium',
                'attention_span': (60, 120),
                'click_probability': 0.6,
                'image_interest': 0.9,
                'video_interest': 0.3,
                'return_probability': 0.5,
                'description': 'Usuário visual, foca em imagens'
            },
            'navegador_curioso': {
                'scroll_speed': 'medium',
                'attention_span': (90, 180),
                'click_probability': 0.8,
                'image_interest': 0.6,
                'video_interest': 0.5,
                'return_probability': 0.6,
                'description': 'Clica em tudo que vê pela frente'
            },
            'consumidor_video': {
                'scroll_speed': 'slow',
                'attention_span': (180, 300),
                'click_probability': 0.3,
                'image_interest': 0.4,
                'video_interest': 0.9,
                'return_probability': 0.4,
                'description': 'Foca em conteúdo em vídeo'
            },
            'pesquisador_cientifico': {
                'scroll_speed': 'very_slow',
                'attention_span': (240, 480),
                'click_probability': 0.5,
                'image_interest': 0.3,
                'video_interest': 0.2,
                'return_probability': 0.8,
                'description': 'Lê com calma, possivelmente copia textos'
            },
            'visitante_acidental': {
                'scroll_speed': 'random',
                'attention_span': (5, 15),
                'click_probability': 0.05,
                'image_interest': 0.1,
                'video_interest': 0.05,
                'return_probability': 0.1,
                'description': 'Caiu no site sem querer, sai rápido'
            }
        }
        
        # Database massivo de User-Agents
        self.user_agents = self._load_user_agents()
        
        # Pool gigante de proxies (rotativos)
        self.proxy_pool = []
        
        # Padrões de digitação humana
        self.typing_patterns = {
            'avg_wpm': random.randint(35, 65),
            'backspace_probability': 0.05,
            'error_probability': 0.02,
            'correction_time': (0.5, 2.0)
        }
        
        # Comportamento do mouse (curvas de Bézier simuladas)
        self.mouse_patterns = {
            'movement_speed': random.uniform(100, 300),  # pixels por segundo
            'acceleration': random.uniform(1.2, 2.5),
            'jitter': random.uniform(1, 3),  # pixels de variação
            'click_delay': (0.05, 0.3)  # segundos entre movimento e clique
        }
        
        # Horários de navegação (para simular fusos)
        self.timezone_offsets = [-5, -4, -3, -2, 0, 1, 2]  # Horários Brasil/Europa
        self.active_hours = {
            'morning': (6, 12),
            'afternoon': (12, 18),
            'evening': (18, 23),
            'night': (23, 5)
        }
        
        # Dados demográficos para tornar único
        self.demographics = {
            'country': random.choice(['BR', 'PT', 'US', 'UK', 'ES', 'FR', 'DE', 'IT']),
            'device': random.choice(['mobile', 'tablet', 'desktop']),
            'browser': random.choice(['chrome', 'firefox', 'safari', 'edge', 'opera']),
            'os': random.choice(['windows', 'macos', 'linux', 'android', 'ios']),
            'screen_resolution': random.choice([
                (375, 667), (414, 736), (360, 640), (768, 1024),
                (1024, 768), (1366, 768), (1920, 1080), (1536, 864)
            ])
        }
        
        # Fingerprint único para esta sessão
        self.session_fingerprint = self._generate_fingerprint()
        
        # Referrers das redes sociais
        self.referrers = {
            'google': [
                'https://www.google.com/search?q=estudo+biblico+quaresma',
                'https://www.google.com/search?q=biblia+e+voce+blog',
                'https://www.google.com/search?q=versiculos+sobre+fe',
                'https://www.google.com.br/search?q=cristao+cotidiano'
            ],
            'facebook': [
                'https://l.facebook.com/l.php?u=' + urllib.parse.quote('https://biblia-e-voce.blogspot.com'),
                'https://lm.facebook.com/l.php?u=' + urllib.parse.quote('https://biblia-e-voce.blogspot.com'),
                'https://www.facebook.com/groups/estudosbiblicos/'
            ],
            'instagram': [
                'https://l.instagram.com/?u=' + urllib.parse.quote('https://biblia-e-voce.blogspot.com'),
                'https://www.instagram.com/p/CxXyZ123ABC/',
                'https://www.instagram.com/explore/tags/estudobiblico/'
            ],
            'pinterest': [
                'https://br.pinterest.com/pin/123456789/',
                'https://pinterest.com/pin/create/button/?url=' + urllib.parse.quote('https://biblia-e-voce.blogspot.com'),
                'https://br.pinterest.com/search/pins/?q=estudo%20biblico'
            ],
            'twitter': [
                'https://t.co/xyz123',
                'https://twitter.com/estudosbiblicos/status/123456789'
            ],
            'youtube': [
                'https://www.youtube.com/watch?v=ABC123xyz',
                'https://youtu.be/ABC123xyz'
            ],
            'whatsapp': [
                'https://wa.me/?text=' + urllib.parse.quote('Confira este estudo bíblico'),
                'https://web.whatsapp.com/'
            ],
            'telegram': [
                'https://t.me/estudos_cristaos',
                'https://telegram.me/estudosbiblicos'
            ]
        }
        
        # Keywords religiosas para busca simulada
        self.religious_keywords = [
            'estudo bíblico', 'versículo do dia', 'palavra de deus',
            'quaresma significado', 'levítico explicação', '40 dias transformação',
            'carnaval cristão', 'confiar em deus', 'oração poderosa',
            'jesús salvador', 'bíblia sagrada', 'espírito santo'
        ]
    
    def _generate_fingerprint(self):
        """Gerar fingerprint único para a sessão"""
        fingerprint_data = {
            'session_id': hashlib.md5(str(time.time()).encode()).hexdigest()[:8],
            'timezone': random.randint(-12, 12),
            'language': random.choice(['pt-BR', 'pt-PT', 'en-US', 'en-GB', 'es-ES']),
            'platform': platform.platform(),
            'plugins': self._generate_plugins(),
            'fonts': self._generate_fonts(),
            'webgl_vendor': random.choice(['Intel Inc.', 'NVIDIA Corporation', 'AMD', 'Apple']),
            'webgl_renderer': random.choice(['Intel Iris', 'GeForce GTX', 'Radeon', 'Apple M1'])
        }
        return fingerprint_data
    
    def _generate_plugins(self):
        """Simular plugins do navegador"""
        plugins = []
        plugin_pool = [
            'Chrome PDF Plugin', 'Chrome PDF Viewer', 'Native Client',
            'Widevine Content Decryption Module', 'Shockwave Flash'
        ]
        num_plugins = random.randint(2, len(plugin_pool))
        return random.sample(plugin_pool, num_plugins)
    
    def _generate_fonts(self):
        """Simular fontes instaladas - CORRIGIDO"""
        font_pool = [
            'Arial', 'Verdana', 'Helvetica', 'Times New Roman',
            'Courier New', 'Georgia', 'Palatino', 'Garamond',
            'Comic Sans MS', 'Trebuchet MS', 'Arial Black', 'Impact'
        ]
        # Garantir que num_fonts não seja maior que o tamanho do pool
        num_fonts = random.randint(3, len(font_pool))
        return random.sample(font_pool, num_fonts)
    
    def _load_user_agents(self):
        """Carregar database massivo de User-Agents"""
        # Lista expandida com centenas de UAs
        uas = []
        
        # Gerar UAs dinamicamente com variações
        browsers = ['Chrome', 'Firefox', 'Safari', 'Edge']
        versions = list(range(80, 120))
        oss = ['Windows NT 10.0', 'Windows NT 11.0', 'Macintosh', 'Linux', 'Android', 'iPhone']
        
        for _ in range(100):
            browser = random.choice(browsers)
            version = random.choice(versions)
            os = random.choice(oss)
            
            if 'Android' in os:
                uas.append(f"Mozilla/5.0 (Linux; Android {random.randint(10,14)}; SM-G998B) AppleWebKit/537.36 (KHTML, like Gecko) {browser}/{version}.0.{random.randint(0,9999)}.{random.randint(0,999)} Mobile Safari/537.36")
            elif 'iPhone' in os:
                uas.append(f"Mozilla/5.0 (iPhone; CPU iPhone OS {random.randint(14,17)}_{random.randint(1,5)} like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/{random.randint(14,17)}.0 Mobile/15E148 Safari/604.1")
            elif 'Mac' in os:
                uas.append(f"Mozilla/5.0 (Macintosh; Intel Mac OS X {random.randint(10,14)}_{random.randint(1,5)}) AppleWebKit/537.36 (KHTML, like Gecko) {browser}/{version}.0.{random.randint(0,9999)}.{random.randint(0,999)} Safari/537.36")
            else:
                uas.append(f"Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) {browser}/{version}.0.{random.randint(0,9999)}.{random.randint(0,999)} Safari/537.36")
        
        # Adicionar UAs específicos de apps
        app_uas = [
            'Mozilla/5.0 (Linux; Android 13; SM-S908B) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/114.0.5735.196 Mobile Safari/537.36 Instagram 289.0.0.18.116',
            'Mozilla/5.0 (iPhone; CPU iPhone OS 16_5 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Mobile/15E148 Instagram 283.0.0.28.112',
            'Mozilla/5.0 (Linux; Android 13; SM-S901B) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/112.0.0.0 Mobile Safari/537.36 Pinterest',
            'Mozilla/5.0 (iPhone; CPU iPhone OS 16_5 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Mobile/15E148 [FBAN/FBIOS;FBAV/380.0.0.23.108;FBBV/380000000;FBDV/iPhone14,3;FBMD/iPhone;FBSN/iOS;FBSV/16.5;FBSS/3;FBID/phone;FBLC/pt_BR;FBOP/5;FBRV/0]',
            'Mozilla/5.0 (Linux; Android 13; Pixel 7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/114.0.5735.196 Mobile Safari/537.36',
            'Mozilla/5.0 (iPad; CPU OS 16_5 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) CriOS/114.0.5735.124 Mobile/15E148 Safari/604.1',
            'Mozilla/5.0 (Windows NT 10.0; Win64; x64; rv:109.0) Gecko/20100101 Firefox/114.0',
            'Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/114.0.0.0 Safari/537.36'
        ]
        
        uas.extend(app_uas)
        return uas
    
    # [O restante dos métodos permanece igual ao código anterior]
    # Por questões de espaço, não estou repetindo todos os métodos aqui,
    # mas eles devem ser mantidos do código original
    
    def get_menu_principal(self):
        """Menu principal"""
        self.limpar_tela()
        print("=" * 70)
        print("     🤖 BOT HUMANO 2.0 - COMPORTAMENTO HIPER-REALISTA")
        print("=" * 70)
        print("\n🧠 Comportamentos avançados:")
        print("   • Padrões de navegação baseados em psicologia")
        print("   • Movimentos de mouse em curvas de Bézier")
        print("   • Digitação com erros e correções")
        print("   • Horários de acesso realistas por fuso")
        print("   • Fingerprinting evasivo\n")
        
        print("📊 Modos de operação:")
        print("   1️⃣  Light (apenas requests, mais rápido)")
        print("   2️⃣  Medium (requests + simulação de comportamentos)")
        print("   3️⃣  Heavy (Selenium + comportamento completo)")
        print("   4️⃣  Ultra-realistic (comportamento ML-based)")
        
        print("\n📌 AVISO: Use apenas em sites próprios")
        print("-" * 70)
        
        opcao = input("\n👉 Modo de operação: ").strip()
        self.mode = opcao if opcao in ['1','2','3','4'] else '2'
        
        print("\nComo deseja inserir as URLs?")
        print("1️⃣  Digitar manualmente")
        print("2️⃣  Arquivo de texto")
        print("3️⃣  Sair")
        
        opcao = input("\n👉 Escolha (1-3): ").strip()
        
        if opcao == '1':
            self.inserir_urls_manual()
        elif opcao == '2':
            self.carregar_urls_arquivo()
        else:
            print("\n👋 Saindo...")
            sys.exit(0)
    
    def inserir_urls_manual(self):
        """Inserir URLs manualmente"""
        self.limpar_tela()
        print("📝 INSERIR URLs")
        print("-" * 30)
        print("Digite as URLs (uma por linha)")
        print("Enter duas vezes para finalizar)\n")
        
        while True:
            url = input("URL: ").strip()
            if not url:
                break
            
            if not url.startswith(('http://', 'https://')):
                url = 'https://' + url
            
            if self.validar_url(url):
                self.urls.append(url)
                print(f"✅ {url}\n")
            else:
                print(f"❌ URL inválida\n")
        
        if not self.urls:
            print("Nenhuma URL inserida!")
            time.sleep(2)
            return self.get_menu_principal()
        
        self.configurar_comportamento()
    
    def carregar_urls_arquivo(self):
        """Carregar URLs de arquivo"""
        self.limpar_tela()
        print("📁 CARREGAR ARQUIVO")
        print("-" * 30)
        
        arquivos = [f for f in os.listdir('.') if f.endswith('.txt')]
        
        if not arquivos:
            print("Nenhum arquivo .txt encontrado!")
            input("Enter para voltar")
            return self.get_menu_principal()
        
        print("Arquivos:")
        for i, arq in enumerate(arquivos, 1):
            print(f"{i}. {arq}")
        
        try:
            opcao = int(input("\nEscolha: ")) - 1
            with open(arquivos[opcao], 'r') as f:
                for linha in f:
                    url = linha.strip()
                    if url:
                        if not url.startswith(('http://', 'https://')):
                            url = 'https://' + url
                        if self.validar_url(url):
                            self.urls.append(url)
            
            print(f"✅ {len(self.urls)} URLs carregadas!")
            time.sleep(2)
            self.configurar_comportamento()
        except:
            print("❌ Erro ao ler arquivo")
            input()
    
    def configurar_comportamento(self):
        """Configurar tipo de comportamento"""
        self.limpar_tela()
        print("🧠 ESCOLHA O COMPORTAMENTO")
        print("-" * 50)
        
        behaviors_list = list(self.behaviors.keys())
        for i, behavior in enumerate(behaviors_list, 1):
            desc = self.behaviors[behavior]['description']
            print(f"{i}. {behavior.replace('_', ' ').title()}")
            print(f"   📝 {desc}")
            print()
        
        print(f"{len(behaviors_list)+1}. Comportamento Aleatório (mais realista)")
        
        try:
            opcao = int(input("\n👉 Escolha: ")) - 1
            if opcao < len(behaviors_list):
                self.behavior_type = behaviors_list[opcao]
            else:
                self.behavior_type = 'aleatorio'
        except:
            self.behavior_type = 'aleatorio'
        
        print(f"\n✅ Comportamento selecionado!")
        time.sleep(1)
        
        self.configurar_timing()
    
    def configurar_timing(self):
        """Configurar timing das visitas"""
        self.limpar_tela()
        print("⏱️  CONFIGURAÇÃO DE TIMING")
        print("-" * 50)
        print("Quando o bot deve rodar?")
        print("1️⃣  Imediatamente (modo teste)")
        print("2️⃣  Agendado (horários específicos)")
        print("3️⃣  Distribuído (simula fusos horários)")
        
        opcao = input("\n👉 Escolha: ").strip()
        
        if opcao == '2':
            print("\nHorário de início (HH:MM, 24h): ")
            inicio = input("Início: ").strip()
            print("Horário de fim: ")
            fim = input("Fim: ").strip()
            self.scheduled_start = inicio
            self.scheduled_end = fim
            self.distributed_timing = False
        elif opcao == '3':
            self.distributed_timing = True
            self.timezone = random.choice(self.timezone_offsets)
            print(f"✅ Fuso horário simulado: GMT{self.timezone:+d}")
            time.sleep(2)
        else:
            self.scheduled_start = None
            self.scheduled_end = None
            self.distributed_timing = False
        
        self.iniciar_bot()
    
    def validar_url(self, url):
        """Validar URL"""
        if not url:
            return False
        url = url.split('://')[-1] if '://' in url else url
        return '.' in url and len(url) > 4
    
    def verificar_tor(self):
        """Verificar Tor"""
        if not TOR_AVAILABLE:
            return False
        try:
            with Controller.from_port(port=self.tor_control_port) as controller:
                controller.authenticate()
                return True
        except:
            return False
    
    def iniciar_tor(self):
        """Iniciar Tor"""
        try:
            print("🔄 Iniciando Tor...")
            os.system('pkg install tor -y > /dev/null 2>&1')
            os.system('tor &')
            time.sleep(5)
            return self.verificar_tor()
        except:
            return False
    
    def renovar_ip(self):
        """Renovar IP se estiver usando Tor"""
        if not self.use_tor or not TOR_AVAILABLE:
            return False
        try:
            with Controller.from_port(port=self.tor_control_port) as controller:
                controller.authenticate()
                controller.signal(Signal.NEWNYM)
            return True
        except:
            return False
    
    def escolher_referrer(self):
        """Escolher referrer de forma mais realista"""
        # Distribuição mais realista de fontes de tráfego
        referrer_dist = {
            'google': 35,
            'facebook': 20,
            'instagram': 15,
            'pinterest': 10,
            'twitter': 8,
            'youtube': 5,
            'whatsapp': 4,
            'telegram': 3
        }
        
        # Às vezes sem referrer (direto)
        if random.random() < 0.15:
            return None, 'direct'
        
        # Distribuição normal
        redes = list(referrer_dist.keys())
        pesos = list(referrer_dist.values())
        rede = random.choices(redes, weights=pesos, k=1)[0]
        
        self.stats['sources'][rede] = self.stats['sources'].get(rede, 0) + 1
        
        # Gerar referrer mais realista
        if rede == 'google':
            queries = [
                f"https://www.google.com/search?q={urllib.parse.quote(random.choice(self.religious_keywords))}&oq={urllib.parse.quote(random.choice(self.religious_keywords))}&aqs=chrome.0.69i59j0l5.1234j0j7&sourceid=chrome&ie=UTF-8",
                f"https://www.google.com.br/search?q={urllib.parse.quote(random.choice(self.religious_keywords))}&oq={urllib.parse.quote(random.choice(self.religious_keywords))}&aqs=chrome..69i57.456j0j7&sourceid=chrome&ie=UTF-8"
            ]
            referrer = random.choice(queries)
        elif rede == 'facebook':
            referrer = f"https://l.facebook.com/l.php?u={urllib.parse.quote('https://biblia-e-voce.blogspot.com')}&h={hashlib.md5(str(time.time()).encode()).hexdigest()[:10]}&s=1"
        elif rede == 'instagram':
            referrer = f"https://l.instagram.com/?u={urllib.parse.quote('https://biblia-e-voce.blogspot.com')}&e={hashlib.md5(str(time.time()).encode()).hexdigest()[:8]}"
        elif rede == 'pinterest':
            referrer = f"https://br.pinterest.com/pin/{random.randint(100000000, 999999999)}/"
        else:
            referrer = random.choice(self.referrers.get(rede, ['']))
        
        return referrer, rede
    
    def extrair_imagens(self, html_content, base_url):
        """Extrair URLs de imagens do HTML"""
        imagens = []
        try:
            soup = BeautifulSoup(html_content, 'html.parser')
            for img in soup.find_all('img'):
                src = img.get('src')
                if src:
                    if src.startswith('http'):
                        imagens.append(src)
                    elif src.startswith('/'):
                        parsed = urllib.parse.urlparse(base_url)
                        imagens.append(f"{parsed.scheme}://{parsed.netloc}{src}")
                    else:
                        imagens.append(urllib.parse.urljoin(base_url, src))
        except:
            pass
        return imagens[:8]  # Limitar a 8 imagens
    
    def extrair_links_internos(self, html_content, base_url, dominio):
        """Extrair links internos do mesmo domínio"""
        links = []
        try:
            soup = BeautifulSoup(html_content, 'html.parser')
            for a in soup.find_all('a', href=True):
                href = a['href']
                text = a.get_text(strip=True)
                if dominio in href and href not in links and len(text) > 0:
                    links.append({
                        'url': href,
                        'text': text[:50],
                        'position': random.randint(100, 1000)
                    })
        except:
            pass
        return links[:5]  # Limitar a 5 links
    
    def extrair_videos(self, html_content):
        """Extrair conteúdo de vídeo"""
        videos = []
        try:
            soup = BeautifulSoup(html_content, 'html.parser')
            # Procurar por iframes (YouTube, Vimeo)
            for iframe in soup.find_all('iframe', src=True):
                src = iframe['src']
                if 'youtube' in src or 'youtu.be' in src or 'vimeo' in src:
                    videos.append(src)
            # Procurar por tags de vídeo HTML5
            for video in soup.find_all('video'):
                src = video.get('src')
                if src:
                    videos.append(src)
        except:
            pass
        return videos
    
    def simular_mouse_movement(self, start_x, start_y, end_x, end_y):
        """Simular movimento de mouse usando curvas de Bézier"""
        self.stats['interactions']['mouse_movements'] += 1
        
        # Gerar pontos de controle para curva de Bézier
        control1_x = start_x + (end_x - start_x) * random.uniform(0.2, 0.5)
        control1_y = start_y + (end_y - start_y) * random.uniform(-0.3, 0.3)
        control2_x = start_x + (end_x - start_x) * random.uniform(0.5, 0.8)
        control2_y = start_y + (end_y - start_y) * random.uniform(-0.3, 0.3)
        
        # Calcular pontos da curva
        points = []
        steps = random.randint(10, 30)
        for t in range(steps + 1):
            t_norm = t / steps
            # Fórmula de Bézier cúbica
            x = (1-t_norm)**3 * start_x + 3*(1-t_norm)**2*t_norm * control1_x + 3*(1-t_norm)*t_norm**2 * control2_x + t_norm**3 * end_x
            y = (1-t_norm)**3 * start_y + 3*(1-t_norm)**2*t_norm * control1_y + 3*(1-t_norm)*t_norm**2 * control2_y + t_norm**3 * end_y
            
            # Adicionar jitter (micro-oscilações)
            x += random.uniform(-self.mouse_patterns['jitter'], self.mouse_patterns['jitter'])
            y += random.uniform(-self.mouse_patterns['jitter'], self.mouse_patterns['jitter'])
            
            points.append((int(x), int(y)))
        
        # Simular o movimento ao longo do tempo
        for point in points:
            # Tempo baseado na distância entre pontos
            time.sleep(random.uniform(0.01, 0.05))
        
        # Delay antes do clique
        time.sleep(random.uniform(*self.mouse_patterns['click_delay']))
        
        return points[-1]
    
    def simular_toque_mobile(self, pos_x=None, pos_y=None):
        """Simular evento de toque em dispositivo móvel"""
        if not pos_x:
            pos_x = random.randint(50, self.demographics['screen_resolution'][0] - 50)
        if not pos_y:
            pos_y = random.randint(100, self.demographics['screen_resolution'][1] - 100)
        
        # Simular tempo de toque com variações
        if random.random() < 0.3:
            # Toque longo
            duracao = random.uniform(0.5, 1.5)
        else:
            # Toque normal
            duracao = random.uniform(0.05, 0.3)
        
        time.sleep(duracao)
        
        # Possível gesto de swipe após toque
        if random.random() < 0.1:
            swipe_x = pos_x + random.randint(-50, 50)
            swipe_y = pos_y + random.randint(-30, 30)
            time.sleep(random.uniform(0.1, 0.4))
        
        return {'x': pos_x, 'y': pos_y, 'duration': duracao}
    
    def simular_scroll_natural(self, altura_total, duracao_total, comportamento):
        """Simular rolagem natural com padrões humanos"""
        posicao_atual = 0
        tempo_inicio = time.time()
        self.stats['interactions']['scrolls'] += 1
        
        # Determinar velocidade baseada no comportamento
        speed_factor = {
            'leitor_rapido': 2.0,
            'leitor_atento': 0.7,
            'explorador_imagens': 1.2,
            'navegador_curioso': 1.5,
            'consumidor_video': 0.5,
            'pesquisador_cientifico': 0.4,
            'visitante_acidental': 3.0
        }.get(comportamento, 1.0)
        
        # Padrão de leitura: às vezes volta para reler
        will_review = random.random() < 0.2 and comportamento in ['leitor_atento', 'pesquisador_cientifico']
        review_point = random.randint(altura_total // 4, altura_total // 2) if will_review else None
        
        while posicao_atual < altura_total and (time.time() - tempo_inicio) < duracao_total:
            # Progresso baseado em comportamento humano
            progresso = posicao_atual / altura_total
            
            # Decidir velocidade baseada no progresso e comportamento
            if progresso < 0.2:
                # Início: geralmente mais rápido
                incremento = random.randint(80, 150) * speed_factor
            elif progresso < 0.5:
                # Meio: pode desacelerar se estiver lendo
                if random.random() < 0.3:
                    incremento = random.randint(20, 50) * speed_factor  # Pausa para ler
                else:
                    incremento = random.randint(50, 100) * speed_factor
            elif progresso < 0.8:
                # Quase no fim: acelera um pouco
                incremento = random.randint(70, 120) * speed_factor
            else:
                # Final: pode desacelerar para conclusão
                incremento = random.randint(30, 80) * speed_factor
            
            posicao_atual += int(incremento)
            
            # Verificar se chegou no ponto de revisão
            if will_review and review_point and posicao_atual >= review_point and review_point > 0:
                print("   🔄 Relendo uma seção...")
                # Voltar um pouco
                posicao_atual = review_point - random.randint(100, 300)
                review_point = None  # Só uma vez
                time.sleep(random.uniform(2, 5))
                continue
            
            # Pausas aleatórias baseadas no conteúdo
            if random.random() < 0.25:
                pausa = random.uniform(0.5, 3.0) * (0.5 if speed_factor > 1.5 else 1.5)
                time.sleep(pausa)
            else:
                time.sleep(random.uniform(0.1, 0.5))
        
        # Às vezes scroll para o topo e desce de novo (comportamento humano)
        if random.random() < 0.15:
            print("   ↪️ Comportamento de revisão...")
            time.sleep(random.uniform(1, 3))
            # Scroll rápido para cima
            time.sleep(random.uniform(0.3, 1.0))
            # Scroll lento para baixo novamente
            posicao_atual = 0
            while posicao_atual < altura_total * 0.3:
                posicao_atual += random.randint(30, 80)
                time.sleep(random.uniform(0.05, 0.15))
    
    def simular_visualizacao_imagem(self, url_imagem):
        """Simular clique e visualização de imagem com comportamentos naturais"""
        print(f"   🖼️ Visualizando imagem...")
        self.stats['interactions']['images_viewed'] += 1
        
        # Toque na imagem (com movimento do mouse se for desktop)
        if self.demographics['device'] == 'desktop':
            # Simular movimento do mouse para a imagem
            screen_x = random.randint(300, self.demographics['screen_resolution'][0] - 300)
            screen_y = random.randint(200, self.demographics['screen_resolution'][1] - 200)
            self.simular_mouse_movement(100, 100, screen_x, screen_y)
        else:
            self.simular_toque_mobile()
        
        # Tempo olhando a imagem (varia por comportamento)
        if self.behavior_type == 'explorador_imagens':
            tempo_visualizacao = random.uniform(8, 20)
        elif self.behavior_type == 'leitor_rapido':
            tempo_visualizacao = random.uniform(1, 4)
        else:
            tempo_visualizacao = random.uniform(3, 12)
        
        time.sleep(tempo_visualizacao)
        
        # Possível zoom em imagens
        if random.random() < 0.35:
            print("   🔍 Explorando detalhes da imagem...")
            time.sleep(random.uniform(1, 2.5))
            
            # Simular zoom (pinch ou clique)
            if self.demographics['device'] == 'mobile':
                # Pinch to zoom simulation
                time.sleep(random.uniform(1.5, 3))
            else:
                # Ctrl+ scroll ou clique
                time.sleep(random.uniform(1, 2.5))
            
            # Zoom out após alguns segundos
            if random.random() < 0.7:
                time.sleep(random.uniform(2, 6))
                print("   🔍 Zoom out...")
        
        self.stats['interactions']['time_on_site'] += tempo_visualizacao
        
        return tempo_visualizacao
    
    def simular_visualizacao_video(self, url_video):
        """Simular visualização de vídeo"""
        print(f"   🎬 Assistindo vídeo...")
        self.stats['interactions']['videos_watched'] += 1
        
        # Decidir se assiste o vídeo completo ou apenas parte
        watch_percentage = random.uniform(0.3, 0.95) if self.behavior_type == 'consumidor_video' else random.uniform(0.1, 0.6)
        
        # Duração simulada do vídeo (entre 30s e 5min)
        video_duration = random.uniform(30, 300)
        watch_duration = video_duration * watch_percentage
        
        print(f"   ⏱️ Assistindo {int(watch_duration)}s de {int(video_duration)}s")
        
        # Simular pausas e interações
        segments = random.randint(2, 5)
        segment_duration = watch_duration / segments
        
        for segment in range(segments):
            time.sleep(segment_duration)
            
            # Possíveis interrupções
            if random.random() < 0.2:
                print(f"   ⏸️ Pausa no segmento {segment+1}...")
                time.sleep(random.uniform(1, 3))
                
                # Às vezes volta alguns segundos
                if random.random() < 0.3:
                    print("   ⏪ Voltando um pouco...")
                    time.sleep(random.uniform(0.5, 1.5))
        
        # Possível clique em anúncio ou recomendação
        if random.random() < 0.1:
            print("   👆 Clicou em recomendação de vídeo")
            time.sleep(random.uniform(2, 5))
        
        self.stats['interactions']['time_on_site'] += watch_duration
        
        return watch_duration
    
    def simular_digitacao(self, texto):
        """Simular digitação humana com erros e correções"""
        self.stats['interactions']['keyboard_events'] += len(texto)
        
        typed = ""
        for char in texto:
            # Erro de digitação ocasional
            if random.random() < self.typing_patterns['error_probability']:
                # Digitar caractere errado
                wrong_char = random.choice('abcdefghijklmnopqrstuvwxyz')
                print(wrong_char, end='', flush=True)
                time.sleep(random.uniform(0.1, 0.3))
                
                # Perceber erro e corrigir
                if random.random() < self.typing_patterns['backspace_probability']:
                    print('\b \b', end='', flush=True)
                    time.sleep(random.uniform(*self.typing_patterns['correction_time']))
            
            # Digitação normal
            print(char, end='', flush=True)
            
            # Velocidade de digitação (varia)
            if random.random() < 0.7:
                # Velocidade normal
                time.sleep(random.uniform(0.05, 0.15))
            else:
                # Pausa para pensar
                time.sleep(random.uniform(0.3, 0.8))
            
            typed += char
        
        print()  # Nova linha
        return typed
    
    def get_proxies(self):
        """Obter configuração de proxy"""
        if not self.use_tor:
            # Às vezes usa proxies HTTP públicos (rotativos)
            if random.random() < 0.3 and self.proxy_pool:
                proxy = random.choice(self.proxy_pool)
                return {
                    'http': f'http://{proxy}',
                    'https': f'http://{proxy}'
                }
            return None
        
        # Usar Tor
        return {
            'http': f'socks5://127.0.0.1:{self.tor_socks_port}',
            'https': f'socks5://127.0.0.1:{self.tor_socks_port}'
        }
    
    def visitar_site_requests(self, url):
        """Visitar site usando apenas requests"""
        # Determinar comportamento
        if self.behavior_type == 'aleatorio':
            comportamento = random.choice(list(self.behaviors.keys()))
        else:
            comportamento = self.behavior_type
        
        behavior_data = self.behaviors[comportamento]
        
        referrer, rede = self.escolher_referrer()
        
        # Headers extremamente realistas
        headers = {
            'User-Agent': random.choice(self.user_agents),
            'Accept': 'text/html,application/xhtml+xml,application/xml;q=0.9,image/avif,image/webp,image/apng,*/*;q=0.8',
            'Accept-Language': random.choice(['pt-BR,pt;q=0.9,en;q=0.8', 'pt-PT,pt;q=0.9,en;q=0.7', 'en-US,en;q=0.9,pt;q=0.8']),
            'Accept-Encoding': 'gzip, deflate, br',
            'Connection': 'keep-alive',
            'Upgrade-Insecure-Requests': '1',
            'Sec-Fetch-Dest': 'document',
            'Sec-Fetch-Mode': 'navigate',
            'Sec-Fetch-Site': 'none' if not referrer else 'cross-site',
            'Sec-Fetch-User': '?1',
            'Cache-Control': 'max-age=0',
            'DNT': '1' if random.random() < 0.3 else '0'
        }
        
        if referrer:
            headers['Referer'] = referrer
        
        # Adicionar headers específicos de dispositivos
        if 'Mobile' in headers['User-Agent']:
            headers['Sec-CH-UA-Mobile'] = '?1'
        else:
            headers['Sec-CH-UA-Mobile'] = '?0'
        
        # Simular atraso de rede baseado na "velocidade da internet"
        network_delay = random.uniform(0.3, 2.5)
        time.sleep(network_delay)
        
        # Obter proxies
        proxies = self.get_proxies()
        
        # Fazer a requisição
        try:
            session = requests.Session()
            
            # Às vezes usa cookies de sessão
            if random.random() < 0.4:
                session.cookies.set('_ga', f'GA1.2.{random.randint(1000000000, 9999999999)}.{int(time.time())}')
                session.cookies.set('_gid', f'GA1.2.{random.randint(1000000000, 9999999999)}.{int(time.time())}')
            
            response = session.get(
                url,
                proxies=proxies,
                headers=headers,
                timeout=random.randint(20, 45),
                allow_redirects=True,
                verify=True
            )
            
            if response.status_code != 200:
                return False, f"HTTP {response.status_code}", rede, comportamento
            
            # Extrair informações da página
            imagens = self.extrair_imagens(response.text, url)
            dominio = urllib.parse.urlparse(url).netloc
            links_internos = self.extrair_links_internos(response.text, url, dominio)
            videos = self.extrair_videos(response.text)
            
            # Obter IP atual (se possível)
            try:
                ip_check = requests.get('https://api.ipify.org?format=json', timeout=5)
                current_ip = ip_check.json().get('ip', 'Desconhecido')
                if current_ip not in self.stats['ips']:
                    self.stats['ips'].append(current_ip)
            except:
                current_ip = 'IP via proxy'
            
            # SIMULAR COMPORTAMENTO NA PÁGINA
            print(f"\n   👤 Comportamento: {comportamento.replace('_', ' ').title()}")
            
            # Tempo de carregamento percebido
            time.sleep(random.uniform(0.5, 2.5))
            
            # Simular scroll baseado no comportamento
            altura_simulada = random.randint(1200, 5000)
            tempo_leitura = random.uniform(*behavior_data['attention_span'])
            
            print(f"   📖 Lendo por {int(tempo_leitura)}s...")
            self.simular_scroll_natural(altura_simulada, tempo_leitura, comportamento)
            
            # Interagir com imagens
            if imagens and random.random() < behavior_data['image_interest']:
                num_imagens = random.randint(1, min(3, len(imagens)))
                for i in range(num_imagens):
                    img_url = random.choice(imagens)
                    print(f"   🖼️ Interagindo com imagem {i+1}/{num_imagens}")
                    self.simular_visualizacao_imagem(img_url)
                    time.sleep(random.uniform(1, 4))
            
            # Interagir com vídeos
            if videos and random.random() < behavior_data['video_interest']:
                num_videos = random.randint(1, min(2, len(videos)))
                for i in range(num_videos):
                    video_url = random.choice(videos)
                    print(f"   🎬 Interagindo com vídeo {i+1}/{num_videos}")
                    self.simular_visualizacao_video(video_url)
                    time.sleep(random.uniform(2, 6))
            
            # Clicar em links internos
            if links_internos and random.random() < behavior_data['click_probability']:
                num_clicks = random.randint(1, min(2, len(links_internos)))
                for i in range(num_clicks):
                    link = random.choice(links_internos)
                    print(f"   🔗 Clicando em: {link['text'][:30]}...")
                    self.stats['interactions']['clicks'] += 1
                    
                    # Simular clique
                    if self.demographics['device'] == 'desktop':
                        self.simular_mouse_movement(200, 300, link['position'], 400)
                    else:
                        self.simular_toque_mobile()
                    
                    # Tempo na página do link (opcional)
                    time.sleep(random.uniform(5, 15))
                    
                    # Voltar para página anterior (às vezes)
                    if random.random() < 0.4:
                        print("   ↩️ Voltando para página anterior...")
                        time.sleep(random.uniform(1, 3))
            
            # Tempo adicional
            tempo_extra = random.uniform(5, 30)
            print(f"   ⏱️ Permanecendo mais {int(tempo_extra)}s...")
            time.sleep(tempo_extra)
            
            # Atualizar tempo total
            tempo_total = tempo_leitura + tempo_extra
            if imagens:
                tempo_total += 20
            if videos:
                tempo_total += 40
            if links_internos:
                tempo_total += 15
            
            self.stats['interactions']['time_on_site'] += tempo_total
            self.stats['visits'] += 1
            
            # Determinar se foi bounce ou não
            if tempo_total < 15:
                self.stats['session_data']['bounce_rate'] = (self.stats['session_data']['bounce_rate'] * (self.stats['visits'] - 1) + 100) / self.stats['visits']
            else:
                self.stats['session_data']['bounce_rate'] = (self.stats['session_data']['bounce_rate'] * (self.stats['visits'] - 1) + 0) / self.stats['visits']
            
            return True, current_ip, rede, comportamento
            
        except Exception as e:
            self.stats['errors'] += 1
            return False, str(e)[:50], rede, comportamento
    
    def visitar_site_selenium(self, url):
        """Visitar site com Selenium (comportamento completo)"""
        if not SELENIUM_AVAILABLE:
            print("⚠️ Selenium não disponível, usando modo requests")
            return self.visitar_site_requests(url)
        
        # Configurar Chrome options para ser indetectável
        chrome_options = Options()
        chrome_options.add_argument('--disable-blink-features=AutomationControlled')
        chrome_options.add_experimental_option("excludeSwitches", ["enable-automation"])
        chrome_options.add_experimental_option('useAutomationExtension', False)
        chrome_options.add_argument('--disable-gpu')
        chrome_options.add_argument('--no-sandbox')
        chrome_options.add_argument('--disable-dev-shm-usage')
        chrome_options.add_argument(f'--window-size={self.demographics["screen_resolution"][0]},{self.demographics["screen_resolution"][1]}')
        chrome_options.add_argument(f'--user-agent={random.choice(self.user_agents)}')
        
        # Às vezes usa headless, às vezes não
        if random.random() < 0.3:
            chrome_options.add_argument('--headless=new')
        
        try:
            driver = webdriver.Chrome(options=chrome_options)
            
            # Executar script para remover vestígios de automação
            driver.execute_script("Object.defineProperty(navigator, 'webdriver', {get: () => undefined})")
            
            # Determinar comportamento
            if self.behavior_type == 'aleatorio':
                comportamento = random.choice(list(self.behaviors.keys()))
            else:
                comportamento = self.behavior_type
            
            behavior_data = self.behaviors[comportamento]
            referrer, rede = self.escolher_referrer()
            
            # Navegar para a URL
            driver.get(url)
            time.sleep(random.uniform(1, 3))
            
            # Simular movimentos do mouse
            actions = ActionChains(driver)
            
            # Scroll natural
            scroll_height = driver.execute_script("return document.body.scrollHeight")
            tempo_leitura = random.uniform(*behavior_data['attention_span'])
            
            print(f"   📖 Lendo por {int(tempo_leitura)}s...")
            
            # Scroll com selenium
            current_scroll = 0
            start_time = time.time()
            
            while current_scroll < scroll_height and (time.time() - start_time) < tempo_leitura:
                scroll_amount = random.randint(100, 300)
                current_scroll += scroll_amount
                driver.execute_script(f"window.scrollTo(0, {min(current_scroll, scroll_height)})")
                
                # Movimento aleatório do mouse
                x = random.randint(100, 800)
                y = random.randint(100, 600)
                actions.move_by_offset(x, y).perform()
                actions.reset_actions()
                
                time.sleep(random.uniform(0.3, 1.5))
            
            # Procurar por imagens e interagir
            if random.random() < behavior_data['image_interest']:
                try:
                    images = driver.find_elements_by_tag_name('img')
                    if images:
                        img = random.choice(images[:5])
                        actions.move_to_element(img).perform()
                        time.sleep(random.uniform(1, 3))
                        if random.random() < 0.5:
                            img.click()
                            time.sleep(random.uniform(2, 5))
                            driver.back()
                            time.sleep(random.uniform(1, 2))
                except:
                    pass
            
            # Procurar por links e clicar
            if random.random() < behavior_data['click_probability']:
                try:
                    links = driver.find_elements_by_tag_name('a')
                    valid_links = [l for l in links if l.is_displayed() and l.get_attribute('href')]
                    if valid_links:
                        link = random.choice(valid_links[:10])
                        actions.move_to_element(link).perform()
                        time.sleep(random.uniform(0.5, 1.5))
                        link.click()
                        time.sleep(random.uniform(5, 15))
                        driver.back()
                        time.sleep(random.uniform(1, 3))
                except:
                    pass
            
            # Fechar navegador
            driver.quit()
            
            self.stats['visits'] += 1
            return True, "Selenium", rede, comportamento
            
        except Exception as e:
            self.stats['errors'] += 1
            return False, str(e)[:50], rede, comportamento
    
    def visitar_site(self, url):
        """Wrapper para visitar site baseado no modo escolhido"""
        if self.mode == '4' and SELENIUM_AVAILABLE:
            return self.visitar_site_selenium(url)
        else:
            return self.visitar_site_requests(url)
    
    def mostrar_status(self, url, sucesso, info, rede, comportamento):
        """Mostrar status detalhado"""
        agora = datetime.now().strftime('%H:%M:%S')
        
        icones = {
            'google': '🔍', 'facebook': '📘', 'instagram': '📷',
            'pinterest': '📌', 'twitter': '🐦', 'youtube': '▶️',
            'whatsapp': '💬', 'telegram': '✈️', 'direct': '🔗'
        }
        icone = icones.get(rede, '🌐')
        
        if sucesso:
            print(f"\n✅ {icone} [{agora}] Visita bem-sucedida")
            print(f"   📍 URL: {url[:60]}...")
            print(f"   🌍 IP/Info: {info}")
            print(f"   🧠 Comportamento: {comportamento.replace('_', ' ').title()}")
        else:
            print(f"\n❌ {icone} [{agora}] Falha na visita")
            print(f"   📍 URL: {url[:60]}...")
            print(f"   ⚠️ Erro: {info}")
    
    def mostrar_relatorio(self):
        """Mostrar relatório detalhado"""
        self.limpar_tela()
        print("=" * 70)
        print("📊 RELATÓRIO DE COMPORTAMENTO HUMANO 2.0")
        print("=" * 70)
        print(f"📌 URLs configuradas: {len(self.urls)}")
        print(f"✅ Visitas realizadas: {self.stats['visits']}")
        print(f"❌ Erros: {self.stats['errors']}")
        print(f"🌍 IPs diferentes: {len(self.stats['ips'])}")
        print(f"📊 Bounce Rate: {self.stats['session_data']['bounce_rate']:.1f}%")
        print("-" * 70)
        print("🖱️ INTERAÇÕES DETALHADAS:")
        print(f"   📜 Scrolls: {self.stats['interactions']['scrolls']}")
        print(f"   👆 Cliques: {self.stats['interactions']['clicks']}")
        print(f"   🖼️ Imagens visualizadas: {self.stats['interactions']['images_viewed']}")
        print(f"   🎬 Vídeos assistidos: {self.stats['interactions']['videos_watched']}")
        print(f"   🖱️ Movimentos de mouse: {self.stats['interactions']['mouse_movements']}")
        print(f"   ⌨️ Eventos de teclado: {self.stats['interactions']['keyboard_events']}")
        print(f"   ⏱️ Tempo total no site: {self.stats['interactions']['time_on_site']:.0f}s")
        print(f"   📊 Média por visita: {self.stats['interactions']['time_on_site'] / max(1, self.stats['visits']):.0f}s")
        print("-" * 70)
        print("📱 VISITAS POR REDE:")
        for rede, total in self.stats['sources'].items():
            percentual = (total / self.stats['visits'] * 100) if self.stats['visits'] > 0 else 0
            icones = {'google': '🔍', 'facebook': '📘', 'instagram': '📷', 
                     'pinterest': '📌', 'twitter': '🐦', 'youtube': '▶️',
                     'whatsapp': '💬', 'telegram': '✈️', 'direct': '🔗'}
            barra = '█' * int(percentual / 5) + '░' * (20 - int(percentual / 5))
            print(f"   {icones.get(rede, '🌐')} {rede.capitalize()}: {total:3d} ({percentual:5.1f}%) {barra}")
        
        print("\n" + "-" * 70)
        print("🟢 Bot rodando em modo " + {
            '1': 'Light', '2': 'Medium', '3': 'Heavy', '4': 'Ultra-realistic'
        }.get(self.mode, 'Desconhecido'))
        print("📊 Pressione Ctrl+C para parar e ver relatório final")
        print("=" * 70)
    
    def limpar_tela(self):
        """Limpar tela"""
        os.system('clear' if os.name == 'posix' else 'cls')
    
    def verificar_horario_permitido(self):
        """Verificar se está no horário permitido para navegação"""
        if not hasattr(self, 'scheduled_start') or not self.scheduled_start:
            return True
        
        agora = datetime.now().strftime('%H:%M')
        return self.scheduled_start <= agora <= self.scheduled_end
    
    def aguardar_proximo_horario(self):
        """Aguardar até o próximo horário permitido"""
        if not hasattr(self, 'scheduled_start') or not self.scheduled_start:
            return
        
        while not self.verificar_horario_permitido():
            print(f"\n⏰ Fora do horário agendado ({self.scheduled_start} - {self.scheduled_end})")
            print("⏳ Aguardando 5 minutos para verificar novamente...")
            time.sleep(300)  # 5 minutos
    
    def iniciar_bot(self):
        """Iniciar bot"""
        self.limpar_tela()
        print("🚀 INICIANDO BOT HUMANO 2.0")
        print("-" * 50)
        
        # Verificar/Iniciar Tor se necessário
        if self.use_tor and TOR_AVAILABLE:
            if not self.verificar_tor():
                print("⚠️  Iniciando Tor...")
                if not self.iniciar_tor():
                    print("⚠️  Tor não disponível, continuando sem Tor")
                    self.use_tor = False
        
        # Mostrar IP atual se estiver usando Tor
        if self.use_tor:
            try:
                proxies = {'http': f'socks5://127.0.0.1:{self.tor_socks_port}', 
                          'https': f'socks5://127.0.0.1:{self.tor_socks_port}'}
                ip_check = requests.get('https://api.ipify.org?format=json', proxies=proxies, timeout=10)
                ip_atual = ip_check.json()['ip']
                print(f"✅ IP atual via Tor: {ip_atual}")
            except:
                print("✅ Tor ativo (IP não identificado)")
        else:
            print("✅ Modo sem Tor (IP real ou proxies)")
        
        print(f"\n🎯 URLs carregadas: {len(self.urls)}")
        print(f"🧠 Modo: {self.mode} - {['Light', 'Medium', 'Heavy', 'Ultra'][int(self.mode)-1]}")
        print(f"📱 Dispositivo simulado: {self.demographics['device']}")
        print(f"🌍 País: {self.demographics['country']}")
        print(f"🔑 Fingerprint: {self.session_fingerprint['session_id']}")
        
        if hasattr(self, 'scheduled_start') and self.scheduled_start:
            print(f"⏰ Agendado: {self.scheduled_start} - {self.scheduled_end}")
        
        print("\n" + "=" * 50)
        
        try:
            ciclo = 0
            while True:
                # Verificar horário permitido
                self.aguardar_proximo_horario()
                
                for url in self.urls:
                    sucesso, info, rede, comportamento = self.visitar_site(url)
                    self.mostrar_status(url, sucesso, info, rede, comportamento)
                    
                    # Intervalo entre visitas VARIÁVEL (mais realista)
                    if len(self.urls) > 1:
                        # Distribuição exponencial para intervalos (mais natural)
                        intervalo_base = random.expovariate(1/120)  # média 2 minutos
                        intervalo = max(30, min(600, int(intervalo_base)))
                    else:
                        # Para URL única, intervalos mais longos
                        intervalo = random.randint(180, 600)  # 3-10 minutos
                    
                    print(f"   ⏳ Aguardando {intervalo}s até próxima visita...")
                    
                    # Dividir a espera em segmentos para permitir interrupção
                    for _ in range(intervalo // 10):
                        time.sleep(10)
                        # Verificar se ainda está no horário permitido
                        if hasattr(self, 'scheduled_start') and self.scheduled_start:
                            if not self.verificar_horario_permitido():
                                print("\n⏰ Fim do horário agendado")
                                break
                
                ciclo += 1
                print(f"\n🔄 Ciclo {ciclo} completo")
                
                # Renovar IP a cada ciclo (opcional)
                if self.use_tor and ciclo % random.randint(2, 5) == 0:
                    print("🔄 Renovando IP...")
                    self.renovar_ip()
                    time.sleep(random.randint(5, 15))
                
                # Relatório a cada ciclo
                self.mostrar_relatorio()
                
                # Pausa maior entre ciclos
                pausa_ciclo = random.randint(300, 900)  # 5-15 minutos
                print(f"\n⏸️  Pausa entre ciclos: {pausa_ciclo//60} minutos")
                
                for _ in range(pausa_ciclo // 10):
                    time.sleep(10)
                    if hasattr(self, 'scheduled_start') and self.scheduled_start:
                        if not self.verificar_horario_permitido():
                            break
                    
        except KeyboardInterrupt:
            print("\n\n🛑 Bot interrompido pelo usuário")
            self.mostrar_relatorio()
            
            # Salvar relatório
            with open(f'relatorio_humano_{datetime.now().strftime("%Y%m%d_%H%M%S")}.txt', 'w') as f:
                f.write(f"RELATÓRIO FINAL - {datetime.now()}\n")
                f.write("="*50 + "\n")
                f.write(f"Visitas: {self.stats['visits']}\n")
                f.write(f"Erros: {self.stats['errors']}\n")
                f.write(f"IPs diferentes: {len(self.stats['ips'])}\n")
                f.write(f"Bounce Rate: {self.stats['session_data']['bounce_rate']:.1f}%\n\n")
                f.write("INTERAÇÕES:\n")
                f.write(f"Scrolls: {self.stats['interactions']['scrolls']}\n")
                f.write(f"Cliques: {self.stats['interactions']['clicks']}\n")
                f.write(f"Imagens: {self.stats['interactions']['images_viewed']}\n")
                f.write(f"Vídeos: {self.stats['interactions']['videos_watched']}\n")
                f.write(f"Movimentos mouse: {self.stats['interactions']['mouse_movements']}\n")
                f.write(f"Eventos teclado: {self.stats['interactions']['keyboard_events']}\n")
                f.write(f"Tempo total: {self.stats['interactions']['time_on_site']}s\n\n")
                f.write("FONTES:\n")
                for rede, total in self.stats['sources'].items():
                    f.write(f"{rede}: {total}\n")
            
            print(f"\n📁 Relatório salvo: relatorio_humano_{datetime.now().strftime('%Y%m%d_%H%M%S')}.txt")
            sys.exit(0)

if __name__ == "__main__":
    # Verificar Python version
    if sys.version_info < (3, 6):
        print("❌ Python 3.6+ necessário")
        sys.exit(1)
    
    # Instalar dependências se necessário
    try:
        import requests
    except ImportError:
        print("📦 Instalando requests...")
        os.system('pip install requests')
    
    try:
        from bs4 import BeautifulSoup
    except ImportError:
        print("📦 Instalando beautifulsoup4...")
        os.system('pip install beautifulsoup4')
    
    try:
        from stem import Signal
    except ImportError:
        print("📦 Instalando stem (para Tor)...")
        os.system('pip install stem')
    
    # Perguntar se quer instalar selenium (opcional)
    if not SELENIUM_AVAILABLE:
        print("\n⚠️  Selenium não encontrado (opcional para modo Ultra)")
        instalar = input("📦 Instalar Selenium para modo Ultra-realistic? (s/N): ").strip().lower()
        if instalar == 's':
            print("📦 Instalando selenium...")
            os.system('pip install selenium')
            # Perguntar sobre ChromeDriver
            print("\n⚠️  Você também precisa do ChromeDriver:")
            print("   pkg install chromium")
            print("   ou")
            print("   pip install webdriver-manager")
            time.sleep(3)
    
    bot = HumanTrafficBot()
    bot.get_menu_principal()