Projeto Pessoal: Physics Engine para Simulação de Sistemas Mecânicos
1. Ideia do projeto
O objetivo deste projeto é desenvolver uma physics engine simples capaz de simular sistemas mecânicos clássicos.
A engine será usada para:
explorar conceitos de física computacional
estudar métodos numéricos de integração
visualizar sistemas dinâmicos
realizar pequenos experimentos computacionais
O projeto também pode servir como base para escrever um artigo ou relatório técnico no futuro.

2. Filosofia do projeto
Alguns princípios importantes:
Implementar primeiro versões simples que funcionem.
Evitar otimização prematura.
Evoluir o sistema gradualmente.
Separar claramente física, simulação e visualização.
Ciclo de desenvolvimento:
funcionar → medir → melhorar

3. Estrutura geral da engine
A engine pode ser organizada em alguns componentes principais.
Partículas
Representam objetos físicos do sistema.
Propriedades principais:
posição
velocidade
massa

Forças
Responsáveis por calcular interações físicas.
Exemplos:
gravidade
mola (Lei de Hooke)
forças externas

Integrador
Atualiza o estado do sistema ao longo do tempo.
Alguns métodos que podem ser implementados:
Euler
Verlet
Runge-Kutta
O objetivo é comparar o comportamento desses métodos em diferentes sistemas.

Mundo de simulação
Objeto responsável por:
armazenar partículas
aplicar forças
executar os passos da simulação

4. Sistemas físicos para experimentar
Alguns sistemas clássicos podem ser usados para testar a engine.
Oscilador massa-mola
Sistema simples com comportamento bem conhecido.
Útil para verificar estabilidade e conservação de energia.

Pêndulo simples
Sistema não linear interessante para testes.

Pêndulo duplo
Sistema caótico muito sensível a erros numéricos.
Excelente para testar a qualidade da simulação.

Sistemas com muitas partículas
Exemplos:
gases
partículas colidindo
gravitação entre vários corpos

5. Experimentos possíveis
A engine pode ser usada para explorar questões como:
como diferentes integradores afetam a simulação
como o passo temporal influencia estabilidade
como a energia total evolui ao longo do tempo
custo computacional de diferentes métodos
Esses experimentos podem gerar gráficos e análises interessantes.

6. Roadmap do projeto
Etapa 1 — Simulação básica
Criar uma simulação simples com:
partículas
posição e velocidade
integração temporal
Objetivo: partículas se movendo na tela.

Etapa 2 — Forças
Adicionar:
gravidade
força de mola
Simular:
oscilador harmônico

Etapa 3 — Sistemas físicos
Implementar:
pêndulo simples
pêndulo duplo

Etapa 4 — Comparação de integradores
Adicionar diferentes métodos de integração e observar diferenças nos resultados.

Etapa 5 — Muitos corpos
Simular sistemas maiores com várias partículas interagindo.

Etapa 6 — Otimizações (opcional)
Somente após tudo funcionar:
paralelização
GPU
compute shaders

7. Resultados esperados
Ao final do projeto espera-se ter:
uma physics engine funcional
vários exemplos de simulação
gráficos e visualizações
possíveis insights sobre métodos numéricos
O projeto também pode servir como base para um artigo técnico ou relatório mais formal no futuro.

8. Possíveis extensões
Algumas direções interessantes para evoluir o projeto:
dinâmica de muitas partículas
colisões entre corpos
simulação de fluidos
otimização com GPU
integração com ferramentas de visualização

