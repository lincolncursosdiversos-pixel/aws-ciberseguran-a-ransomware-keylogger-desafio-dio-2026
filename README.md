# Simulação e Reflexão Defensiva do Desafio DIO AWS Cibersegurança 2026 

Este repositório reúne anotações práticas e reflexões de estudo sobre o comportamento de Ransomware e Keylogger simulados em Python dentro de um diretório isolado. O foco não está na reprodução ofensiva, mas no que o experimento revela sobre rastros no sistema operacional e camadas de defesa.

## Tecnologias e Instalação

• Python (3.15.3): linguagem interpretada de alto nível que orquestra os experimentos em ambiente isolado; instalação pelo instalador oficial do Python.
• pathlib (biblioteca padrão do Python 3.15.3): módulo nativo para manipulação orientada a objetos de caminhos e arquivos no diretório de testes; não requer pip install.
• cryptography (51.0.1): biblioteca de primitivas criptográficas usada na cifragem e decifragem autenticada dos arquivos fictícios; instalação via pip install cryptography==51.0.1.
• tkinter (biblioteca padrão do Python 3.15.3): interface gráfica padrão do Python (Tcl/Tk) empregada para exibir a janela local de aviso simulado; não requer pip install (em sistemas Unix, pode exigir pacote do gerenciador do sistema operacional).
• pynput (1.8.2): biblioteca multiplataforma usada para monitorar eventos de teclado em laboratório e registrá-los em arquivo .txt; instalação via pip install pynput==1.8.2.
bash
pip install cryptography==51.0.1 pynput==1.8.2
Use code with caution.

## O Que Aprendemos na Prática


1. Ransomware Simulado

• Cifrar é simples; proteger a chave é o ponto crítico: com receitas de alto nível como Fernet, a cifragem e a reversão dos arquivos fictícios exigem poucas linhas, mostrando que a perda real nasce da custódia da chave e da ausência de cópias isoladas.
• O comportamento deixa rastros claros: percorrer arquivos em sequência e gravar conteúdo de alta entropia gera volume anômalo de I/O, exatamente o sinal observado por soluções de antivírus e EDR.
• O impacto também é psicológico: a janela local de aviso mostra como ataques reais combinam bloqueio técnico com senso de urgência para forçar decisões precipitadas.

2. Keylogger Simulado

• APIs legítimas têm uso dual: a captura de teclas depende dos mesmos mecanismos de acessibilidade e escuta de eventos usados por ferramentas comuns de automação.
• Furtividade superficial não esconde o processo: ocultar a janela não remove o processo da árvore de execução nem elimina bloqueios de permissão impostos pelo sistema operacional.
• Exfiltração cria dependência de rede: registrar teclas localmente tem alcance limitado até o envio automático por e-mail, etapa que expõe conexões de saída passíveis de bloqueio e auditoria.

## Reflexão sobre Defesa

• Antivírus e EDR: a detecção comportamental supera a checagem isolada por assinatura ao interromper gravações massivas e ganchos globais de teclado.
• Firewall: restringir portas de saída não essenciais em estações de trabalho reduz a chance de envio automático de logs para fora da rede.
• Sandboxing e menor privilégio: testar scripts em pastas e máquinas isoladas, sem privilégios administrativos no uso diário, limita o raio de impacto.
• Conscientização do usuário: como a execução inicial costuma depender de engenharia social, desconfiar de anexos, links e pedidos urgentes continua sendo a barreira mais decisiva.

## Estrutura Mínima

• README.md: síntese técnica, instalação e aprendizados defensivos.
• sandbox_files/: diretório exclusivo para arquivos fictícios de teste.
• SECURITY.md: escopo educacional e regras de isolamento do laboratório.
