#!/data/data/com.termux/files/usr/bin/python3
# -*- coding: utf-8 -*-

import requests
import time
import random
import sys
import os
from datetime import datetime

class TrafficBot:
    def __init__(self):
        self.urls = []
        self.modo = "proxy"  # "tor" ou "proxy"
        self.proxies_list = self.carregar_proxies()
        self.user_agents = [
            'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36',
            'Mozilla/5.0 (iPhone; CPU iPhone OS 17_1_1 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/17.1 Mobile/15E148 Safari/604.1',
            'Mozilla/5.0 (Linux; Android 14; SM-S918B) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.6099.144 Mobile Safari/537.36',
            'Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36'
        ]
        self.stats = {'visits': 0, 'errors': 0, 'ips_usados': []}
    
    def carregar_proxies(self):
        """Carrega lista de proxies públicos"""
        return [
            # Brasil
            'http://177.67.84.202:999',
            'http://187.60.54.122:8080',
            'http://189.126.107.52:8080',
            'http://179.124.143.43:8080',
            'http://177.124.184.34:8080',
            'http://191.36.158.29:8080',
            # EUA
            'http://192.111.130.5:8080',
            'http://68.188.33.27:8080',
            'http://204.199.110.140:8080',
            # Europa
            'http://176.9.75.42:8080',
            'http://82.223.13.194:8080',
            'http://185.161.210.73:8080',
            # Ásia
            'http://47.242.228.86:8080',
            'http://203.150.128.162:8080',
        ]
    
    def get_menu_principal(self):
        """Menu principal"""
        self.limpar_tela()
        print("=" * 50)
        print("     BOT DE TRÁFEGO - MODO SEM TOR")
        print("=" * 50)
        print("\n📌 Use apenas em sites próprios")
        print("⚠️  Versão usando proxies públicos\n")
        
        print("Como deseja inserir as URLs?")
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
        
        self.configurar_velocidade()
    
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
            self.configurar_velocidade()
        except:
            print("❌ Erro ao ler arquivo")
            input()
    
    def configurar_velocidade(self):
        """Configurar velocidade das visitas"""
        self.limpar_tela()
        print("⚙️ VELOCIDADE")
        print("-" * 30)
        print("1️⃣ Lento (30-60s)")
        print("2️⃣ Médio (15-30s)")
        print("3️⃣ Rápido (5-15s)")
        print("4️⃣ Muito rápido (2-5s)")
        
        opcao = input("\nEscolha: ").strip()
        
        if opcao == '1':
            self.min_delay, self.max_delay = 30, 60
        elif opcao == '2':
            self.min_delay, self.max_delay = 15, 30
        elif opcao == '3':
            self.min_delay, self.max_delay = 5, 15
        elif opcao == '4':
            self.min_delay, self.max_delay = 2, 5
        else:
            self.min_delay, self.max_delay = 15, 30
        
        self.iniciar_bot()
    
    def validar_url(self, url):
        """Validar URL"""
        if not url:
            return False
        url = url.split('://')[-1] if '://' in url else url
        return '.' in url and len(url) > 4
    
    def visitar_com_proxy(self, url):
        """Visitar usando proxy"""
        proxy = random.choice(self.proxies_list)
        proxies = {
            'http': proxy,
            'https': proxy
        }
        
        headers = {
            'User-Agent': random.choice(self.user_agents),
            'Accept': 'text/html,application/xhtml+xml,application/xml;q=0.9,*/*;q=0.8',
            'Accept-Language': random.choice(['pt-BR,pt;q=0.9', 'en-US,en;q=0.9']),
            'Accept-Encoding': 'gzip, deflate',
            'Connection': 'keep-alive',
            'Referer': random.choice([
                'https://www.google.com/',
                'https://www.facebook.com/',
                'https://www.instagram.com/'
            ])
        }
        
        try:
            response = requests.get(url, 
                                  proxies=proxies, 
                                  headers=headers, 
                                  timeout=10,
                                  allow_redirects=True)
            
            self.stats['visits'] += 1
            return True, f"Proxy: {proxy.split('://')[-1]}"
        except Exception as e:
            self.stats['errors'] += 1
            return False, str(e)[:20]
    
    def visitar_direto(self, url):
        """Visitar diretamente (sem proxy)"""
        headers = {
            'User-Agent': random.choice(self.user_agents),
            'Accept': 'text/html,application/xhtml+xml,application/xml;q=0.9,*/*;q=0.8',
            'Accept-Language': random.choice(['pt-BR,pt;q=0.9', 'en-US,en;q=0.9']),
        }
        
        try:
            response = requests.get(url, headers=headers, timeout=10)
            self.stats['visits'] += 1
            return True, "Direto"
        except Exception as e:
            self.stats['errors'] += 1
            return False, str(e)[:20]
    
    def mostrar_status(self, url, sucesso, info):
        """Mostrar status"""
        agora = datetime.now().strftime('%H:%M:%S')
        status = "✅" if sucesso else "❌"
        print(f"{status} [{agora}] {url[:40]}... - {info}")
    
    def limpar_tela(self):
        """Limpar tela"""
        os.system('clear' if os.name == 'posix' else 'cls')
    
    def iniciar_bot(self):
        """Iniciar bot"""
        self.limpar_tela()
        print("=" * 50)
        print("🚀 BOT INICIADO")
        print("=" * 50)
        print(f"URLs: {len(self.urls)}")
        print(f"Velocidade: {self.min_delay}-{self.max_delay}s")
        print(f"Proxies: {len(self.proxies_list)} disponíveis")
        print("\n" + "-" * 50)
        print("Pressione Ctrl+C para parar")
        print("-" * 50 + "\n")
        
        # Mostrar URLs
        for i, url in enumerate(self.urls, 1):
            print(f"{i}. {url}")
        print("\n" + "-" * 50 + "\n")
        
        try:
            ciclo = 0
            while True:
                for url in self.urls:
                    # 70% chance de usar proxy, 30% direto
                    if random.random() < 0.7:
                        sucesso, info = self.visitar_com_proxy(url)
                    else:
                        sucesso, info = self.visitar_direto(url)
                    
                    self.mostrar_status(url, sucesso, info)
                    
                    # Delay aleatório
                    delay = random.randint(self.min_delay, self.max_delay)
                    time.sleep(delay)
                
                ciclo += 1
                print(f"\n🔄 Ciclo {ciclo} completo | Visitas: {self.stats['visits']} | Erros: {self.stats['errors']}\n")
                
        except KeyboardInterrupt:
            print("\n\n🛑 Bot parado")
            print(f"📊 Total: {self.stats['visits']} visitas, {self.stats['errors']} erros")
            
            # Salvar relatório
            with open('relatorio.txt', 'w') as f:
                f.write(f"Relatório - {datetime.now()}\n")
                f.write(f"Visitas: {self.stats['visits']}\n")
                f.write(f"Erros: {self.stats['errors']}\n")
            
            sys.exit(0)

if __name__ == "__main__":
    # Verificar requests
    try:
        import requests
    except ImportError:
        os.system('pip install requests')
        print("✅ Requests instalado. Execute novamente.")
        sys.exit(0)
    
    bot = TrafficBot()
    bot.get_menu_principal()