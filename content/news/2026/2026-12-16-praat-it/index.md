---
title: 'From the Galaxy Tool Development Workshop to My First Interactive Tool: Bringing Praat to Galaxy'
date: '2026-12-16'
tease: "Everyone can contribute to Galaxy! Get inspired, just as I did! With the help of the Galaxy community, I managed to integrate the well-known speech analysis software Praat into Galaxy and learned a lot about containerisation, Git, and Galaxy Interactive Tools along the way."
hide_tease: false
subsites: [global, eu, freiburg]
tags: [tools, humanities, phonetics]
contributions:
  authorship:
    - wallajess
    - IvoLeist
    - Sch-Da
  funding:
    - ai4social
    - eu
    - nfditextplus
---

## Helping Galaxy Community Members Grow

This blog post continues the story of Jessica Wallace, one of the earliest members of the Digital Humanities and Social Sciences Community. Early on, she saw potential in using Galaxy for phonetics analysis to make community tools available for people without programming skills.
You can read all the details in our [previous blog post](https://galaxyproject.org/news/2026-12-03-mfa-new-fave)
Upon Jessica's suggestion and with her feedback, the Freiburg Galaxy Team introduced several phonestics tools to Galaxy.
[Special Interest Groups](https://galaxyproject.org/community/sig): the Digital Humanities and Social Sciences Community. 
Go back to our [previous blog post](https://galaxyproject.org/news/2026-12-03-mfa-new-fave) to read how 
[Jessica Wallace](https://github.com/wallajess), one of our earliest community members, 
helped lay the groundwork with her vision of bringing phonetic research workflows into Galaxy.
Continue here to learn and hopefully get inspired by how she went from suggesting tools as a researcher
to becoming a tool developer herself.

Jessica, the stage is yours!

## Planting the seed for my first Galaxy Tool contribution: The Galaxy Tool Development Workshop at Freiburg University

Everything started with the Galaxy Tool Development Workshop in October 2026 held in Freiburg, Germany ([Recap](https://galaxyproject.org/news/2026-10-20-tool-dev-workshop-outcomes)). Encouraged by one of the workshop hosts, [Paul Zierep](https://galaxyproject.org/hall-of-fame/paulzierep), who introduced the concept of interactive tools (ITs), I got inspired to bring the well-known speech analysis software [Praat](https://www.praat.org/) into Galaxy. 

However, as I learned in the workshop, contributing an IT to Galaxy is not a trivial task, as it not only requires a good understanding of Galaxy but also containerisation. Thus, I took advantage of the workshop's "bring your own tool hackathon session" to convince one of the workshop helpers, [Ivo Leist](https://galaxyproject.org/hall-of-fame/ivoleist), of the idea. As a contributor to [Galaxy's Social Sciences & Digital Humanities community](https://galaxyproject.eu/community/social-science-digital-humanities/) affiliated with the [AI4Social+](https://cordis.europa.eu/project/id/101292886) project and former hackathon junkie, always open for new challenges, he was immediately on board.

Thus, the following weeks were filled with ad hoc online meetings and intensive debugging sessions.
These sessions taught Ivo and me a lot about containerisation, Git, and Galaxy ITs. Now we 
are very happy to present the first version of the Praat Galaxy Interactive Tool.

## What is Praat and why is it important for phonetic research?

Working with speech data often involves more than running automated analyses. 
Researchers need to listen to recordings, inspect acoustic properties, examine word and phone boundaries, 
and create or refine phonetic annotations. Praat, a free software package for speech analysis and phonetics,
is one of the most widely used tools for this kind of work, offering a rich environment for speech analysis and annotation.
Its introductory publication alone has received [over 5,000 scientific citations](https://openalex.org/works/W1875231349).
Praat allows researchers to visualise and analyse audio signals, inspect spectrograms, measure acoustic properties, and create or edit annotations using TextGrid files. This adds neatly to other tools already on Galaxy, like Montreal Forced Aligner (MFA) and new-fave.

Due to Jessica's suggestions, Galaxy already enabled the alignment of transcriptions with their audio files through MFA, and the extraction of vowel formant measurements using new-fave. But researchers had to export the aligned TextGrids and leave the Galaxy platform to check and correct the automatic alignments before they could be processed in new-fave. This was time-consuming and messy. 
Wouldn't it be much better if you could use Praat directly within Galaxy alongside the rest of your speech research workflow?

## Connecting Praat with other speech tools in Galaxy

One of the main advantages of having Praat available in Galaxy is that it can be combined with existing tools for speech processing and analysis.
The phonetic research workflow outlined in our previous blog post can now be carried out entirely within Galaxy:

1. MFA: Generate automatic word-/phone-level alignments from audio recordings and their corresponding transcriptions.

2. Praat: Manually inspect/correct the TextGrid files generated by MFA

3. new-fave: Extract vowel formant measurements using the corrected TextGrid files and their corresponding audio recordings.

Together, these tools support a workflow that connects automated processing with detailed human analysis. Rather than moving files between separate applications and environments, researchers can keep their data, annotations, and analysis results organised within Galaxy.

<iframe 
  title="Phonetic research workflow using MFA, Praat and new-fave" 
  style="width: 100%; height: 550px; border: none;"
  src="https://usegalaxy.eu/published/workflow?id=14482352e3c5d6c5&embed=true&buttons=true&about=false&heading=false&minimap=false&zoom_controls=true&initialX=-20&initialY=-20&zoom=0.6"
  >
</iframe>
[View and import the phonetic research workflow on Galaxy Europe](https://usegalaxy.eu/published/workflow?id=14482352e3c5d6c5)

For step-by-step instructions, follow our tutorial [Phonetic research using MFA, Praat, and new-fave](https://gxy.io/GTN:T00585) on the Galaxy Training Network.

## From speech recordings to phonetic annotations directly in your browser: Praat in Galaxy

Especially when moving between local applications and online analysis environments such as Galaxy,
it can be challenging to keep track of files, annotations, and results. This was precisely what I was experiencing
first-hand: I often had to download the aligned TextGrids, open them in Praat, edit the boundaries, 
and then upload the results back to Galaxy for further analysis. Bringing Praat into Galaxy streamlines this process and bridges this gap in the phonetic research workflow.

The new Praat Interactive Tool provides a desktop environment that runs directly in your web browser.
There is no need to install Praat or configure a local working environment: simply launch the tool from Galaxy and start working. It is not only neater to do all your research in one place, but it also lowers the barrier for researchers who might not always be allowed to install tools by themselves.
You can provide audio recordings in WAV format and annotation files in TextGrid format. These files are made available inside the interactive environment, where you can open and work with them in Praat. When you finish, you can export your TextGrid annotations back to Galaxy. 
Input files are copied into the working environment, so your original datasets remain unchanged.
This makes it possible to combine Praat's interactive analysis capabilities with Galaxy's data management and reproducibility features and easily share each step of your analysis, if needed. Below is a screenshot
of Praat running inside Galaxy (EU).

![Screenshot of Praat in Galaxy](./praat-screenshot.png)

Whether you are refining forced alignments, examining acoustic properties, or creating TextGrid annotations, 
you can now do this work directly within Galaxy – without installing Praat on your own computer. 
Give Praat in Galaxy a try and bring interactive speech analysis into your Galaxy workflows! 

<div style="display:grid; grid-template-columns:repeat(auto-fit,minmax(190px,1fr)); gap:0.75rem;">
  <a 
    class="btn btn-primary" 
    href="https://usegalaxy.eu/?tool_id=interactive_tool_praat" 
    target="_blank" rel="noopener noreferrer"
    >
    Run Praat on Galaxy Europe
  </a>
</div>

I hope it can also benefit others. For me, having Praat as an Interactive Tool in Galaxy not only allows me 
to run my entire speech analysis workflow in one place, but also unlocks another badge on my Galaxy journey: Tool Developer! 
All thanks to the workshop and the help of Ivo, Paul and the Freiburg Galaxy Team!