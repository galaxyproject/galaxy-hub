---
components: true
---

<MermaidEmbed>

```mermaid
flowchart LR
    audio["Audio recording"]
    transcription["Transcription"]

    subgraph dictionaryPrep["MFA dictionary preparation"]
        direction TB
        findWords("`Find unknown words`")
        reviewWords("`Editor: Review unknown words and extend dictionary`")
        updatedDictionary["Updated dictionary"]

        findWords --> reviewWords --> updatedDictionary
    end

    subgraph mfaStage["MFA alignment"]
        direction TB
        align("Phone-level alignment")
        textgrid["`TextGrid files:
Word & phone boundaries`"]

        align --> textgrid
    end

    subgraph praatStage["Praat"]
        direction TB
        inspect("Inspect & manually correct alignments")
        corrected["Corrected TextGrid files"]

        inspect --> corrected
    end

    subgraph newFaveStage["new-fave"]
        direction TB
        extract("Vowel formant extraction")
        formants["Vowel formant data"]

        extract --> formants
    end

    transcription --> dictionaryPrep
    audio ~~~ dictionaryPrep
    dictionaryPrep --> mfaStage
    transcription --> mfaStage
    audio --> mfaStage
    mfaStage --> praatStage
    audio --> praatStage
    praatStage --> newFaveStage
    audio --> newFaveStage

    style dictionaryPrep fill:none,stroke:#64748b,stroke-width:1px
    style mfaStage fill:none,stroke:#64748b,stroke-width:1px
    style praatStage fill:none,stroke:#64748b,stroke-width:1px
    style newFaveStage fill:none,stroke:#64748b,stroke-width:1px

    classDef tool fill:#dbeafe,stroke:#2563eb,stroke-width:2px,color:#1e40af
    classDef interactive fill:#f3e8ff,stroke:#9333ea,stroke-width:2px,color:#6b21a8
    classDef data fill:#dcfce7,stroke:#16a34a,stroke-width:1.5px,color:#166534

    class findWords,align,extract tool
    class reviewWords,inspect interactive
    class audio,transcription,updatedDictionary,textgrid,corrected,formants data
```

</MermaidEmbed>

<div style="max-width:400px; margin:0 auto;">

<MermaidEmbed>

```mermaid
flowchart LR
    subgraph Legend["Legend"]
        direction LR
        legend_data["Input / output data"]
        legend_tool("Galaxy Tool")
        legend_interactive("Galaxy#nbsp;Interactive#nbsp;tool")

        legend_data ~~~ legend_tool ~~~ legend_interactive
    end

    style Legend fill:none,stroke:#94a3b8,stroke-width:1px

    classDef tool fill:#dbeafe,stroke:#2563eb,stroke-width:2px,color:#1e40af
    classDef interactive fill:#f3e8ff,stroke:#9333ea,stroke-width:2px,color:#6b21a8
    classDef data fill:#dcfce7,stroke:#16a34a,stroke-width:1.5px,color:#166534

    class legend_tool tool
    class legend_interactive interactive
    class legend_data data
```

</MermaidEmbed>

</div>