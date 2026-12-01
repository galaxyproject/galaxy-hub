---
components: true
---

<MermaidEmbed>
```mermaid
flowchart LR
    O["Audio recording"]
    T["Transcription"]
    M("MFA:<br/>Phone-level alignment")
    B["TextGrid files:<br/>Word & phone boundaries"]
    P("Praat:<br/>Inspect & manually correct alignments")
    C["Corrected TextGrid files"]
    N("new-fave:<br/>Vowel formant extraction")
    D["Vowel formant data"]

    O --> M
    T --> M
    M --> B
    B --> P
    O --> P
    P --> C
    C --> N
    O --> N
    N --> D
    %% Styles
    classDef tool fill:#dbeafe,stroke:#2563eb,stroke-width:2px,color:#1e40af
    classDef humanLoop fill:#ffedd5,stroke:#ea580c,stroke-width:2px,stroke-dasharray:5\,3,color:#9a3412
    classDef interactive fill:#f3e8ff,stroke:#9333ea,stroke-width:2px,color:#6b21a8
    classDef data fill:#dcfce7,stroke:#16a34a,stroke-width:1.5px,color:#166534

    %% Assign classes
    class N,L4 tool
    class M,L2 humanLoop
    class P,L3 interactive
    class O,T,B,C,D,L1 data
```
</MermaidEmbed>

<div style="max-width:400px; margin:0 auto;">

<MermaidEmbed>

```mermaid
flowchart LR
    %% Legend
    subgraph Legend["Legend"]
        direction LR

        legend_data["Input / output data"]
        legend_tool("Galaxy Tool")
        legend_interactive("Galaxy Interactive tool")

        legend_data ~~~ legend_tool ~~~ legend_interactive
    end

    %% Legend container style
    style Legend fill:none,stroke:#94a3b8,stroke-width:1px

    %% Node styles
    classDef tool fill:#dbeafe,stroke:#2563eb,stroke-width:2px,color:#1e40af
    classDef interactive fill:#f3e8ff,stroke:#9333ea,stroke-width:2px,color:#6b21a8
    classDef data fill:#dcfce7,stroke:#16a34a,stroke-width:1.5px,color:#166534

    %% Assign classes
    class legend_tool tool
    class legend_interactive interactive
    class legend_data data
```

</MermaidEmbed>

</div>