#Ransomware, Keylogger e Estratégias de Defesa

Estudo Técnico, Reflexões e Aprendizados em Segurança da Informação

📑 Sumário

🎯 Objetivo do Projeto

📌 1. Ransomware — Funcionamento, Estratégias e Riscos

1.1. Funcionamento de um ransomware

1.2. Vulnerabilidades exploradas

1.3. Simulação Ética de Ransomware

🖥️ 2. Keylogger — Estudos e Conceitos

2.1. Funcionamento básico

2.2. Técnicas utilizadas por keyloggers reais

2.3. Riscos éticos e legais

🔐 3. Comparação Técnica: Ransomware × Keylogger

🛡️ 4. Estratégias de Defesa e Prevenção

4.1. Antivírus e EDR

4.2. Firewall e Monitoramento

4.3. Sandboxing

4.4. Backup e Recuperação

4.5. Conscientização do Usuário

📚 5. Conclusão

🎯 Objetivo do Projeto

Este projeto tem como finalidade estudar e documentar, de forma educacional e ética, o funcionamento de dois tipos de malware amplamente usados em ataques reais:
Ransomware
Keylogger

O foco está em compreender, analisar e refletir sobre suas estratégias, técnicas e impactos — sempre sem desenvolver ferramentas maliciosas reais.

📌 1. Ransomware — Funcionamento, Estratégias e Riscos

O ransomware é um dos ataques mais destrutivos da atualidade. Ele bloqueia o acesso da vítima a seus próprios arquivos e exige pagamento (resgate) para devolvê-los.

🔍 1.1. Funcionamento de um ransomware

Fluxo típico de um ataque:

1. Vetor de Infecção

E-mail phishing

Downloads suspeitos

Porta RDP exposta

Exploração de falhas no sistema

2. Execução Inicial

Instalação silenciosa

Verificação de máquina virtual para evitar análise

3. Reconhecimento

Busca diretórios e compartilhamentos

Tenta excluir shadow copies

Escala privilégios

4. Criptografia

Seleção de tipos de arquivos (doc, pdf, jpg etc.)

Uso de AES + RSA

Substituição dos arquivos originais pelos criptografados

5. Nota de Resgate

Criação de arquivo como:

README_RECUPERE_SEUS_ARQUIVOS.txt

6. Exfiltração

Ransomware modernos agora roubam dados antes de criptografar (duplo sequestro).

🔍 1.2. Vulnerabilidades Exploradas

Falta de treinamento do usuário

Serviços expostos sem proteção

Backups mal configurados

Sistemas sem patches

Uso de contas administrativas

🔍 1.3. Simulação Ética de Ransomware

Para fins educacionais, é possível simular:

Mover arquivos para outra pasta (sem criptografar)

Criar "nota de resgate" fictícia

Exigir arquivo-sentinela para liberar execução

Essas simulações ajudam a entender:

Fluxo operacional

Impacto de um ataque

Técnicas de engenharia reversa

Detecção comportamental

Sem causar danos reais.

🖥️ 2. Keylogger — Estudos e Conceitos

Keyloggers são programas destinados a registrar teclas digitadas por um usuário, normalmente para fins maliciosos.

🔍 2.1. Funcionamento Básico

O programa monitora eventos de teclado

Armazena o que foi digitado

Pode enviar logs para o atacante

🔍 2.2. Técnicas Usadas por Keyloggers Reais

Hooks globais de teclado

Injeção de DLL em processos

Modo stealth (sem janelas abertas)

Registro persistente

Exfiltração via e-mail/HTTP/FTP

🔍 2.3. Riscos Éticos e Legais

Desenvolver keylogger real pode violar:

Privacidade

Legislações de dados

Termos de uso de sistemas

Em ambiente educacional, simula-se:

Input capturado apenas dentro de uma janela

Sem captura global

Sem envio externo

Registros apenas locais e controlados

🔐 3. Comparação Técnica: Ransomware × Keylogger
Característica	Ransomware	Keylogger
Objetivo	Sequestrar arquivos	Capturar informações
Impacto	Altíssimo	Alto
Evasão	Criptografia e exclusão de backups	Stealth e persistência
Persistência	Execução automática	Registry / serviços
Exfiltração	Às vezes	Frequentemente
Deteção	Difícil	Moderada

🛡️ 4. Estratégias de Defesa e Prevenção

🔰 4.1. Antivírus e EDR

EDR analisa:

Comportamento de processos

Alterações em massa de arquivos

Hooks de teclado

Comunicação suspeita com servidores externos

🔰 4.2. Firewall e Monitoramento

Bloqueio de portas vulneráveis

Filtro de anexos maliciosos

Detecta tráfego de exfiltração

Impede conexões com Command & Control

🔰 4.3. Sandboxing

Permite:

Executar arquivos em ambiente isolado

Identificar ransomware criptografando arquivos falsos

Detectar keylogger tentando acessar input global

🔰 4.4. Backup e Recuperação

Estratégia 3–2–1:

3 cópias de cada arquivo

2 mídias diferentes

1 cópia offline

Backups são a principal defesa contra ransomware.

🔰 4.5. Conscientização do Usuário

Treinar os usuários para:

Identificar phishing

Evitar links suspeitos

Não baixar arquivos não verificados

Maioria das infecções ocorre por erro humano.

🎓 5. Reflexão Pessoal

Durante o desenvolvimento deste projeto:

Aprendi que segurança da informação depende tanto de pessoas quanto de tecnologia. Compreender o funcionamento de ransomware e keyloggers ampliou minha visão sobre:

Engenharia de malware

Vetores de ataque

Práticas de defesa

Importância de backups

Necessidade de educação contínua

Também compreendi a importância de simulações seguras para aprendizado ético, sem causar danos ao ambiente.

📚 6. Conclusão

Este estudo apresentou uma análise completa sobre:

Estrutura e funcionamento de malwares

Técnicas exploradas por atacantes

Medidas eficientes de defesa

Simulações éticas e seguras

A segurança é um processo contínuo, baseado em:

Monitoramento

Boas práticas

Tecnologias atualizadas

Educação do usuário

Este projeto reforça que a melhor defesa é uma combinação de conhecimento técnico e comportamento seguro.
