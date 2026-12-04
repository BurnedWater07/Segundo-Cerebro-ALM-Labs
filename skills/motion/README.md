# Motion, animação e interação (10)

Consulte [o índice geral](../README.md) para regras de segurança, modos de invocação e integração.

| Skill | Modo / agente | Finalidade e critério de consulta | Dependências / limites |
| --- | --- | --- | --- |
| [animate](animate/SKILL.md) | S · C | Criar uma animação com propósito, curva, duração e interrupção; CSS primeiro quando suficiente. | `RECIPES.md`; CSS/WAAPI, Motion opcional; links de easing dispensáveis; referências a skills não importadas. |
| [animation-performance](animation-performance/SKILL.md) | S · C | Diagnosticar jank, composição, layout/paint e re-render por frame. | DevTools/profiler e dispositivo real para medir; CSS/WAAPI/Motion conforme stack. |
| [animation-vocabulary](animation-vocabulary/SKILL.md) | S · H/C | Nomear efeito descrito em linguagem comum; não implementar. | Glossário local; sem ferramenta externa necessária. |
| [apple-design-emil](apple-design-emil/SKILL.md) | S · C | Gestos físicos, springs, momentum, interrupção e materiais Apple na web. | CSS/JS e recursos de interação do projeto; nome interno duplicado com `apple-design`. |
| [framer-motion-layout](framer-motion-layout/SKILL.md) | S · C | Reflow, reordenação, shared elements e saída de componentes React. | React + `motion/react` (referência ^11), `reference.md`; conferir versão instalada; não instalar automaticamente. |
| [gsap-core](gsap-core/SKILL.md) | S · C | Tweens GSAP, easing, stagger, responsividade e reduced motion. | `gsap` instalado; docs externas opcionais; verificar licença do pacote separadamente. |
| [gsap-react](gsap-react/SKILL.md) | S · C | Integração GSAP com React/Next.js, refs, `useGSAP`, cleanup e SSR. | React, `gsap`, `@gsap/react` se usado; comandos npm exigem autorização. |
| [gsap-scrolltrigger](gsap-scrolltrigger/SKILL.md) | S · C | Scroll-linked, pin, scrub e parallax em projetos GSAP. | `gsap` e plugin ScrollTrigger; testar layout, reduced motion e cleanup. |
| [gsap-timeline](gsap-timeline/SKILL.md) | S · C | Sequenciamento, labels, nesting e controle de playback. | `gsap`; complemento somente se houver coreografia. |
| [review-animations](review-animations/SKILL.md) | M · C | Revisão explícita de motion existente, não construção; indicar problemas e evidências. | `STANDARDS.md`, código e render quando possível; não remover animações sem autorização de edição. |

## Seleção e limites

Escolha a biblioteca já instalada. Use `animate` para construção, `animation-performance` para diagnóstico, `review-animations` apenas por solicitação explícita. GSAP e Motion são alternativas de implementação. `apple-design-emil` tem nome interno duplicado com `apple-design` em [design](../design/README.md).
