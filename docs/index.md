---
title: Documentation
description: Guides and reference for my homelab
hero:
  layout: split-left
  tagline: Guides and reference for my homelab
  announcement:
    text: Setup OrcaSlicer here
    link: /3d-printer/orcaslicer/
  image:
    file: "@assets/documentation.svg"
  actions:
    - text: Homelab
      link: /reference/homelab/
      icon: right-arrow
    - text: 3D Printer
      link: /reference/3d-printer/
      icon: right-arrow
---

import { Card, CardGrid, LinkCard } from '@astrojs/starlight/components';
import { ContainerSection } from 'lucode-starlight/components';

<ContainerSection>
  # Highlights

  <CardGrid>
    <LinkCard
      title="Homepage"
      description="Visit my homepage to see what I'm up to and learn more about me."
      href="https://www.alexlebens.dev"
    ></LinkCard>
    <LinkCard
      title="Read the Starlight docs"
      description="This site is built with Starlight, the Astro documentation theme. Check out the docs to learn more."
      href="https://starlight.astro.build/"
    ></LinkCard>
    <LinkCard
      title="Get started with the 3D Printer"
      description="Guide for setting up OrcaSlicer"
      href="https://docs.alexlebens.dev/3d-printer/orcaslicer/"
    ></LinkCard>
  </CardGrid>
</ContainerSection>
