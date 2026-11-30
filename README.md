<div align="center">

# Awesome Craft GCP [![Awesome](https://awesome.re/badge.svg)](https://awesome.re)

> A curated list of open-source tools for Google Cloud, including official client libraries, Terraform and Pulumi providers, the Cloud Foundation Toolkit, GKE and container tools, local emulators, Functions Framework and Cloud Run samples, data and BigQuery tools, Vertex AI and MCP tooling, security and FinOps utilities and learning material.

<img src="assets/craft-gcp.svg" alt="Pixel-art teal pipeline-room with data pipes, a query grid and compute cubes on a workbench, labelled CRAFT GCP" width="100%">

![Tools](https://img.shields.io/badge/tools-59-6366f1?style=for-the-badge)
[![Categories](https://img.shields.io/badge/categories-9-0ea5e9?style=for-the-badge)](#contents)
[![Combined stars](https://img.shields.io/badge/combined_stars-309.5k-f59e0b?style=for-the-badge&logo=github)](#-leaderboard)
[![Stars](https://img.shields.io/github/stars/EdisonTKPcom/Awesome-Craft-GCP?style=for-the-badge&color=22c55e)](https://github.com/EdisonTKPcom/Awesome-Craft-GCP/stargazers)
[![Last commit](https://img.shields.io/github/last-commit/EdisonTKPcom/Awesome-Craft-GCP?style=for-the-badge&color=ec4899)](https://github.com/EdisonTKPcom/Awesome-Craft-GCP/commits/main)

</div>

Google Cloud itself is a proprietary cloud platform and is not an entry. The gcloud CLI shipped in the Google Cloud SDK is a Google distribution and is not listed as an open-source project; open client libraries, GitHub Actions that install or authenticate gcloud, and related tools are. This list covers those official client libraries, infrastructure-as-code tools, GKE and container tooling, local emulators, Functions Framework and Cloud Run samples, data and BigQuery tools, Vertex AI and MCP tooling, security and FinOps utilities, and learning material. Agent Development Kit and the Vertex AI Python SDK are listed in Awesome Craft Gemini; this list points to them rather than repeating those entries. Offensive security tools are marked for authorized testing only. Every GitHub entry below was checked on 2026-11-20.

## Contents

- [Dashboard](#dashboard)
- [Client libraries and CLIs](#client-libraries-and-clis)
- [Infrastructure as code](#infrastructure-as-code)
- [GKE and container tools](#gke-and-container-tools)
- [Local emulators](#local-emulators)
- [Serverless and Cloud Run](#serverless-and-cloud-run)
- [Data and BigQuery](#data-and-bigquery)
- [AI tools](#ai-tools)
- [Security and FinOps](#security-and-finops)
- [Learning and documentation](#learning-and-documentation)
- [Related lists](#related-lists)
- [Star history](#star-history)

## Dashboard

<style>
.ev-fact{border-bottom:3px solid #0f172a;padding-bottom:1px}
.ev-goal{border-bottom:3px dashed #0f172a;padding-bottom:1px}
.ev-est{border-bottom:3px dotted #0f172a;padding-bottom:1px}
</style>

<table>
<tr>
<td align="center"><h2><span class="ev-fact">59</span></h2>listed projects</td>
<td align="center"><h2><span class="ev-fact">9</span></h2>categories</td>
<td align="center"><h2><span class="ev-est">309.5k</span></h2>combined GitHub stars</td>
<td align="center"><h2><span class="ev-est">82.1k</span></h2>combined forks</td>
<td align="center"><h2><span class="ev-est">39/59</span></h2>pushed in the last 30 days</td>
<td align="center"><h2><span class="ev-fact">13</span></h2>languages</td>
</tr>
</table>

**Evidence tags**

<table>
<tr><th>Tag</th><th>Style</th><th>Meaning</th></tr>
<tr><td><span class="ev-fact">FACT</span></td><td>solid underline</td><td>A measured figure, with the source named.</td></tr>
<tr><td><span class="ev-goal">GOAL</span></td><td>dashed underline</td><td>A stated roadmap, price, ship date or plan, not a result.</td></tr>
<tr><td><span class="ev-est">ESTIMATE</span></td><td>dotted underline</td><td>A sum or count we computed from the facts.</td></tr>
</table>

This snapshot's dashboard has no GOAL figures. None of the dashboard numbers come from project roadmaps.

**Sources and method**

- Star counts, fork counts, licences and archived flags are <span class="ev-fact">FACT</span> values from each project's public GitHub repository page on 2026-11-20. The unauthenticated GitHub REST API was rate-limited on the machine that built this snapshot, so those pages were used instead of `GET /repos`.
- Last-push dates are <span class="ev-fact">FACT</span> values from each repository's commits Atom feed on 2026-11-20. Existence of every GitHub URL was checked with `git ls-remote`.
- Primary languages are <span class="ev-fact">FACT</span> values from the shields.io GitHub linguist language badge on 2026-11-20. Repositories with no detectable language are omitted from the language count.
- Combined stars (<span class="ev-est">309.5k</span>) and combined forks (<span class="ev-est">82.1k</span>) are <span class="ev-est">ESTIMATE</span>s: the arithmetic sum of those per-repository FACT counts, with no weighting and no unique-user deduplication. A person who stars two projects is counted twice. The totals cover only repositories for which that field was counted (59 of 59 entries for stars, 59 of 59 for forks).
- Pushed in the last 30 days (<span class="ev-est">39/59</span>) is an <span class="ev-est">ESTIMATE</span>: the number of listed entries whose FACT last-push date is on or after 2026-10-21. The denominator is the number of entries for which a date was counted.
- Language and category counts, and the licence badges, are <span class="ev-est">ESTIMATE</span>s of FACT fields. Star badges next to each entry update live and may differ from this snapshot.

### 🏆 Leaderboard

Star counts in this table are FACT values from the snapshot. The bars are only a visual scale.

<table>
<tr><th>Rank</th><th>Project</th><th>Kind</th><th align="right">Stars</th><th></th></tr>
<tr><td align="center">🥇</td><td><b>Distroless</b></td><td>GKE and container tools</td><td align="right"><span class="ev-fact">23.3k</span></td><td><code>████████████████████</code></td></tr>
<tr><td align="center">🥈</td><td><b>ADK for Python</b></td><td>AI tools</td><td align="right"><span class="ev-fact">22.3k</span></td><td><code>███████████████████</code></td></tr>
<tr><td align="center">🥉</td><td><b>Online Boutique</b></td><td>Learning and documentation</td><td align="right"><span class="ev-fact">21.2k</span></td><td><code>██████████████████</code></td></tr>
<tr><td align="center">4</td><td><b>Generative AI on Google Cloud</b></td><td>AI tools</td><td align="right"><span class="ev-fact">18.0k</span></td><td><code>███████████████</code></td></tr>
<tr><td align="center">5</td><td><b>MCP Toolbox for Databases</b></td><td>AI tools</td><td align="right"><span class="ev-fact">16.9k</span></td><td><code>███████████████</code></td></tr>
<tr><td align="center">6</td><td><b>Skaffold</b></td><td>GKE and container tools</td><td align="right"><span class="ev-fact">15.9k</span></td><td><code>██████████████</code></td></tr>
<tr><td align="center">7</td><td><b>Kaniko</b></td><td>GKE and container tools</td><td align="right"><span class="ev-fact">15.7k</span></td><td><code>██████████████</code></td></tr>
<tr><td align="center">8</td><td><b>Prowler</b></td><td>Security and FinOps</td><td align="right"><span class="ev-fact">15.3k</span></td><td><code>█████████████</code></td></tr>
<tr><td align="center">9</td><td><b>Terraformer</b></td><td>Infrastructure as code</td><td align="right"><span class="ev-fact">14.5k</span></td><td><code>████████████</code></td></tr>
<tr><td align="center">10</td><td><b>Infracost</b></td><td>Security and FinOps</td><td align="right"><span class="ev-fact">12.6k</span></td><td><code>███████████</code></td></tr>
</table>


### Stars by category

These category totals are ESTIMATE sums of the per-repository FACT star counts.

```mermaid
pie showData
    title Combined GitHub stars by category
    "Client libraries and CLIs" : 23927
    "Infrastructure as code" : 22779
    "GKE and container tools" : 70181
    "Local emulators" : 5987
    "Serverless and Cloud Run" : 10668
    "Data and BigQuery" : 14799
    "AI tools" : 58864
    "Security and FinOps" : 51691
    "Learning and documentation" : 50568
```

### Licences

![Apache-2.0](https://img.shields.io/badge/Apache--2.0-52-64748b?style=flat-square) ![MPL-2.0](https://img.shields.io/badge/MPL--2.0-1-64748b?style=flat-square) ![BSD-2-Clause](https://img.shields.io/badge/BSD--2--Clause-1-64748b?style=flat-square) ![MIT](https://img.shields.io/badge/MIT-1-64748b?style=flat-square) ![GPL-3.0](https://img.shields.io/badge/GPL--3.0-1-64748b?style=flat-square) ![BSD-3-Clause](https://img.shields.io/badge/BSD--3--Clause-1-64748b?style=flat-square) ![Custom](https://img.shields.io/badge/Custom-1-64748b?style=flat-square) ![GPL-2.0](https://img.shields.io/badge/GPL--2.0-1-64748b?style=flat-square)

These badge counts are ESTIMATE tallies of the SPDX identifier recorded for each repository. "Custom" or "None" means GitHub could not match a standard SPDX licence. Where a licence file in the tree could be read, the entry text names it. Read each project licence before you use it. Mixed-licence repositories, non-OSI licences, source-available or open-core projects, and tools that depend on proprietary Google Cloud APIs or accounts are flagged in the entry text.

## Client libraries and CLIs

Official Google Cloud client libraries and related command-line tools. Google Cloud and the gcloud CLI in the Google Cloud SDK are proprietary distributions and are not entries. The setup-gcloud Action installs that CLI. The older standalone python-bigquery repository is archived into the Python monorepo and is not listed separately.

- [Google Cloud C++ Client Libraries](https://github.com/googleapis/google-cloud-cpp) - Idiomatic C++ client libraries for Google Cloud services. ![Stars](https://img.shields.io/github/stars/googleapis/google-cloud-cpp?style=flat-square&label=%E2%AD%90)
- [Google Cloud Client Libraries for .NET](https://github.com/googleapis/google-cloud-dotnet) - Idiomatic .NET client libraries for Google Cloud services. ![Stars](https://img.shields.io/github/stars/googleapis/google-cloud-dotnet?style=flat-square&label=%E2%AD%90)
- [Google Cloud Client Libraries for Go](https://github.com/googleapis/google-cloud-go) - Idiomatic Go client libraries for Google Cloud services. ![Stars](https://img.shields.io/github/stars/googleapis/google-cloud-go?style=flat-square&label=%E2%AD%90)
- [Google Cloud Client Libraries for Java](https://github.com/googleapis/google-cloud-java) - Idiomatic Java client libraries for Google Cloud services. ![Stars](https://img.shields.io/github/stars/googleapis/google-cloud-java?style=flat-square&label=%E2%AD%90)
- [Google Cloud Client Libraries for Node.js](https://github.com/googleapis/google-cloud-node) - Idiomatic Node.js client libraries for Google Cloud services. ![Stars](https://img.shields.io/github/stars/googleapis/google-cloud-node?style=flat-square&label=%E2%AD%90)
- [Google Cloud Client Libraries for PHP](https://github.com/googleapis/google-cloud-php) - Idiomatic PHP client libraries for Google Cloud services. ![Stars](https://img.shields.io/github/stars/googleapis/google-cloud-php?style=flat-square&label=%E2%AD%90)
- [Google Cloud Client Libraries for Python](https://github.com/googleapis/google-cloud-python) - Idiomatic Python client libraries for Google Cloud services. The earlier googleapis/python-bigquery repository is archived; its README states that the BigQuery client now lives in this monorepo. ![Stars](https://img.shields.io/github/stars/googleapis/google-cloud-python?style=flat-square&label=%E2%AD%90)
- [Google Cloud Client Libraries for Ruby](https://github.com/googleapis/google-cloud-ruby) - Idiomatic Ruby client libraries for Google Cloud services. ![Stars](https://img.shields.io/github/stars/googleapis/google-cloud-ruby?style=flat-square&label=%E2%AD%90)
- [Google GitHub Actions auth](https://github.com/google-github-actions/auth) - A GitHub Action for authenticating to Google Cloud. This snapshot last saw a push on 2026-07-29. ![Stars](https://img.shields.io/github/stars/google-github-actions/auth?style=flat-square&label=%E2%AD%90)
- [gsutil](https://github.com/GoogleCloudPlatform/gsutil) - A Python command-line tool for accessing Google Cloud Storage, including bucket and object management. The README states that gsutil is a legacy Cloud Storage CLI, is minimally maintained, and is no longer the recommended CLI, and that gcloud storage commands in the Google Cloud CLI should be used instead. ![Stars](https://img.shields.io/github/stars/GoogleCloudPlatform/gsutil?style=flat-square&label=%E2%AD%90)
- [setup-gcloud](https://github.com/google-github-actions/setup-gcloud) - A GitHub Action for installing and configuring the gcloud CLI. The gcloud CLI itself is a Google Cloud SDK distribution and is not listed as an open-source project. This snapshot last saw a push on 2026-04-07. ![Stars](https://img.shields.io/github/stars/google-github-actions/setup-gcloud?style=flat-square&label=%E2%AD%90)

## Infrastructure as code

Tools for defining Google Cloud infrastructure as code. The core Terraform and Pulumi projects are listed in Awesome Craft DevOps; this section keeps the Google providers, Config Connector, and the Cloud Foundation Toolkit and Fabric.

- [Cloud Foundation Fabric](https://github.com/GoogleCloudPlatform/cloud-foundation-fabric) - End-to-end modular samples and a landing-zone toolkit for Terraform on Google Cloud. ![Stars](https://img.shields.io/github/stars/GoogleCloudPlatform/cloud-foundation-fabric?style=flat-square&label=%E2%AD%90)
- [Cloud Foundation Toolkit](https://github.com/GoogleCloudPlatform/cloud-foundation-toolkit) - A toolkit that publishes Google Cloud best practices as code. ![Stars](https://img.shields.io/github/stars/GoogleCloudPlatform/cloud-foundation-toolkit?style=flat-square&label=%E2%AD%90)
- [Config Connector](https://github.com/GoogleCloudPlatform/k8s-config-connector) - A Kubernetes add-on for managing Google Cloud resources through Kubernetes APIs. ![Stars](https://img.shields.io/github/stars/GoogleCloudPlatform/k8s-config-connector?style=flat-square&label=%E2%AD%90)
- [Pulumi GCP](https://github.com/pulumi/pulumi-gcp) - A Pulumi resource package that provides multi-language access to Google Cloud Platform. ![Stars](https://img.shields.io/github/stars/pulumi/pulumi-gcp?style=flat-square&label=%E2%AD%90)
- [Terraform Google Project Factory](https://github.com/terraform-google-modules/terraform-google-project-factory) - A Terraform module that creates an opinionated Google Cloud project using Shared VPC, IAM and Google Cloud APIs. This snapshot last saw a push on 2026-09-30. ![Stars](https://img.shields.io/github/stars/terraform-google-modules/terraform-google-project-factory?style=flat-square&label=%E2%AD%90)
- [Terraform Google provider](https://github.com/hashicorp/terraform-provider-google) - The Terraform provider for Google Cloud Platform. The licence file is MPL-2.0. ![Stars](https://img.shields.io/github/stars/hashicorp/terraform-provider-google?style=flat-square&label=%E2%AD%90)
- [Terraformer](https://github.com/GoogleCloudPlatform/terraformer) - A CLI that generates Terraform configuration and state from existing infrastructure (reverse Terraform). The README states that the project is no longer maintained and is deprecated, that this is not an official Google product, and that the repository was archived on 16 March 2026. This repository is archived. This snapshot last saw a push on 2026-03-16. ![Stars](https://img.shields.io/github/stars/GoogleCloudPlatform/terraformer?style=flat-square&label=%E2%AD%90)

## GKE and container tools

Tools commonly used with Google Kubernetes Engine and Google-origin container workflows. Kubernetes itself is not repeated here. Kaniko is archived and is flagged in the entry.

- [container-structure-test](https://github.com/GoogleContainerTools/container-structure-test) - A tool for validating the structure of container images. This snapshot last saw a push on 2026-04-15. ![Stars](https://img.shields.io/github/stars/GoogleContainerTools/container-structure-test?style=flat-square&label=%E2%AD%90)
- [Distroless](https://github.com/GoogleContainerTools/distroless) - Language-focused container images that contain only an application and its runtime dependencies, without a package manager, shell or other programs found in a standard Linux distribution. ![Stars](https://img.shields.io/github/stars/GoogleContainerTools/distroless?style=flat-square&label=%E2%AD%90)
- [go-containerregistry](https://github.com/google/go-containerregistry) - A Go library and CLIs for working with container registries. ![Stars](https://img.shields.io/github/stars/google/go-containerregistry?style=flat-square&label=%E2%AD%90)
- [Kaniko](https://github.com/GoogleContainerTools/kaniko) - A tool for building container images from a Dockerfile inside a container or Kubernetes cluster, without depending on a Docker daemon. The README states that the project is archived and no longer developed or maintained, and that kaniko is not an officially supported Google product. This repository is archived. This snapshot last saw a push on 2025-06-03. ![Stars](https://img.shields.io/github/stars/GoogleContainerTools/kaniko?style=flat-square&label=%E2%AD%90)
- [ko](https://github.com/ko-build/ko) - A tool for building and deploying Go applications as container images. ![Stars](https://img.shields.io/github/stars/ko-build/ko?style=flat-square&label=%E2%AD%90)
- [Skaffold](https://github.com/GoogleContainerTools/skaffold) - A tool for repeatable Kubernetes development, including building, pushing and deploying applications. ![Stars](https://img.shields.io/github/stars/GoogleContainerTools/skaffold?style=flat-square&label=%E2%AD%90)

## Local emulators

Local stand-ins for Google Cloud Storage and the Firebase Local Emulator Suite. The emulator suite ships in the Firebase CLI; Firebase itself is a hosted product and is not listed.

- [fake-gcs-server](https://github.com/fsouza/fake-gcs-server) - A Google Cloud Storage emulator and testing library. This snapshot last saw a push on 2026-09-09. ![Stars](https://img.shields.io/github/stars/fsouza/fake-gcs-server?style=flat-square&label=%E2%AD%90)
- [Firebase CLI](https://github.com/firebase/firebase-tools) - The Firebase command-line tools, including the Firebase Local Emulator Suite for local development against Firebase and Google Cloud backend services. Firebase itself is a hosted Google product and is not an entry. ![Stars](https://img.shields.io/github/stars/firebase/firebase-tools?style=flat-square&label=%E2%AD%90)

## Serverless and Cloud Run

Portable Functions Framework runtimes, Cloud Run samples, buildpacks, and Knative Serving, the Kubernetes runtime related to Cloud Run. Cloud Run itself is not open source.

- [Cloud Run samples](https://github.com/GoogleCloudPlatform/cloud-run-samples) - Sample applications for Cloud Run. This snapshot last saw a push on 2026-04-20. ![Stars](https://img.shields.io/github/stars/GoogleCloudPlatform/cloud-run-samples?style=flat-square&label=%E2%AD%90)
- [Functions Framework for Go](https://github.com/GoogleCloudPlatform/functions-framework-go) - A Functions-as-a-Service framework for writing portable Go functions. This snapshot last saw a push on 2025-05-21. Stale: last push 2025-05-21, more than 12 months before 2026-11-30. ![Stars](https://img.shields.io/github/stars/GoogleCloudPlatform/functions-framework-go?style=flat-square&label=%E2%AD%90)
- [Functions Framework for Java](https://github.com/GoogleCloudPlatform/functions-framework-java) - A Functions-as-a-Service framework for writing portable Java functions. This snapshot last saw a push on 2026-08-05. ![Stars](https://img.shields.io/github/stars/GoogleCloudPlatform/functions-framework-java?style=flat-square&label=%E2%AD%90)
- [Functions Framework for Node.js](https://github.com/GoogleCloudPlatform/functions-framework-nodejs) - A Functions-as-a-Service framework for writing portable Node.js functions. This snapshot last saw a push on 2026-06-29. ![Stars](https://img.shields.io/github/stars/GoogleCloudPlatform/functions-framework-nodejs?style=flat-square&label=%E2%AD%90)
- [Functions Framework for Python](https://github.com/GoogleCloudPlatform/functions-framework-python) - A Functions-as-a-Service framework for writing portable Python functions. This snapshot last saw a push on 2026-07-16. ![Stars](https://img.shields.io/github/stars/GoogleCloudPlatform/functions-framework-python?style=flat-square&label=%E2%AD%90)
- [Google Cloud Buildpacks](https://github.com/GoogleCloudPlatform/buildpacks) - Builders and buildpacks designed to run on Google Cloud's container platforms. ![Stars](https://img.shields.io/github/stars/GoogleCloudPlatform/buildpacks?style=flat-square&label=%E2%AD%90)
- [Knative Serving](https://github.com/knative/serving) - A Kubernetes-based, scale-to-zero, request-driven compute runtime. Cloud Run is a Google Cloud service related to this project; Cloud Run itself is not open source and is not an entry. ![Stars](https://img.shields.io/github/stars/knative/serving?style=flat-square&label=%E2%AD%90)

## Data and BigQuery

Open-source tools for data processing and BigQuery, including Apache Beam (which has a Dataflow runner), Dataform, Cloud SQL Auth Proxy and gcsfuse.

- [Apache Beam](https://github.com/apache/beam) - A unified model and SDKs for defining batch and streaming data-parallel processing pipelines, with runners that execute them on distributed backends including Google Cloud Dataflow. ![Stars](https://img.shields.io/github/stars/apache/beam?style=flat-square&label=%E2%AD%90)
- [BigQuery Utils](https://github.com/GoogleCloudPlatform/bigquery-utils) - Scripts, UDFs, views and other utilities for migration and data-warehouse operations in BigQuery. This snapshot last saw a push on 2026-06-17. ![Stars](https://img.shields.io/github/stars/GoogleCloudPlatform/bigquery-utils?style=flat-square&label=%E2%AD%90)
- [Cloud SQL Auth Proxy](https://github.com/GoogleCloudPlatform/cloud-sql-proxy) - A utility for connecting securely to Cloud SQL instances. ![Stars](https://img.shields.io/github/stars/GoogleCloudPlatform/cloud-sql-proxy?style=flat-square&label=%E2%AD%90)
- [Dataform](https://github.com/dataform-co/dataform) - A framework for managing SQL-based data operations in BigQuery. ![Stars](https://img.shields.io/github/stars/dataform-co/dataform?style=flat-square&label=%E2%AD%90)
- [gcsfuse](https://github.com/GoogleCloudPlatform/gcsfuse) - A user-space file system for interacting with Google Cloud Storage. ![Stars](https://img.shields.io/github/stars/GoogleCloudPlatform/gcsfuse?style=flat-square&label=%E2%AD%90)

## AI tools

Sample code and MCP tooling for Vertex AI and Gemini on Google Cloud. Agent Development Kit and the Vertex AI Python SDK are listed in full in Awesome Craft Gemini; the entries here are short pointers. The Gemini CLI and cookbooks also live on that list.

- [ADK for Python](https://github.com/google/adk-python) - An open-source, code-first Python framework for building, evaluating and deploying AI agents. Also listed, with the other ADK language ports, in Awesome Craft Gemini. ![Stars](https://img.shields.io/github/stars/google/adk-python?style=flat-square&label=%E2%AD%90)
- [Generative AI on Google Cloud](https://github.com/GoogleCloudPlatform/generative-ai) - Sample code and notebooks for generative AI on Google Cloud, including the Gemini platform. ![Stars](https://img.shields.io/github/stars/GoogleCloudPlatform/generative-ai?style=flat-square&label=%E2%AD%90)
- [MCP Toolbox for Databases](https://github.com/googleapis/mcp-toolbox) - An open-source MCP server for connecting AI agents, IDEs and applications to enterprise databases. The README states that the repository was previously published as googleapis/genai-toolbox under the name Gen AI Toolbox for Databases. ![Stars](https://img.shields.io/github/stars/googleapis/mcp-toolbox?style=flat-square&label=%E2%AD%90)
- [Vertex AI samples](https://github.com/GoogleCloudPlatform/vertex-ai-samples) - Sample notebooks and code for Vertex AI on Google Cloud. ![Stars](https://img.shields.io/github/stars/GoogleCloudPlatform/vertex-ai-samples?style=flat-square&label=%E2%AD%90)
- [Vertex AI SDK for Python](https://github.com/googleapis/python-aiplatform) - The Python SDK for Gemini Enterprise Agent Platform, formerly known as Vertex AI. Also listed in Awesome Craft Gemini. ![Stars](https://img.shields.io/github/stars/googleapis/python-aiplatform?style=flat-square&label=%E2%AD%90)

## Security and FinOps

Security posture and cost tools that cover Google Cloud. Several multi-cloud tools are also listed in Awesome Craft AWS, and Prowler is also listed in Awesome Craft Cybersecurity. Forseti Security is archived. Offensive tools are for authorized testing only.

- [Cloud Custodian](https://github.com/cloud-custodian/cloud-custodian) - A rules engine for cloud security, cost optimisation and governance, with policies written in a YAML DSL. Also listed in Awesome Craft AWS. ![Stars](https://img.shields.io/github/stars/cloud-custodian/cloud-custodian?style=flat-square&label=%E2%AD%90)
- [CloudSploit](https://github.com/aquasecurity/cloudsploit) - An open-source project for detecting security risks and misconfigurations in cloud accounts, including Google Cloud. The licence file is GPL-3.0. Also listed in Awesome Craft AWS. This snapshot last saw a push on 2026-09-22. ![Stars](https://img.shields.io/github/stars/aquasecurity/cloudsploit?style=flat-square&label=%E2%AD%90)
- [Forseti Security](https://github.com/forseti-security/forseti-security) - A community-driven collection of open-source tools for improving the security of Google Cloud Platform environments. The README's archiving notice states that Google planned to archive the repository by the end of June 2023 and that there would be no additional support from Google. This repository is archived. This snapshot last saw a push on 2023-06-05. The earlier GoogleCloudPlatform/forseti-security URL redirects here. ![Stars](https://img.shields.io/github/stars/forseti-security/forseti-security?style=flat-square&label=%E2%AD%90)
- [GCPBucketBrute](https://github.com/RhinoSecurityLabs/GCPBucketBrute) - A tool for enumerating Google Cloud Storage buckets. Use only on projects you own or have permission to test. This snapshot last saw a push on 2023-05-26. Stale: last push 2023-05-26, more than 12 months before 2026-11-30. ![Stars](https://img.shields.io/github/stars/RhinoSecurityLabs/GCPBucketBrute?style=flat-square&label=%E2%AD%90)
- [Infracost](https://github.com/infracost/infracost) - Cloud cost intelligence for engineers, AI coding agents and CI/CD, including Google Cloud estimates. Also listed in Awesome Craft AWS. ![Stars](https://img.shields.io/github/stars/infracost/infracost?style=flat-square&label=%E2%AD%90)
- [Komiser](https://github.com/mlabouardy/komiser) - An open-source, cloud-agnostic resource manager for analysing and managing cloud cost, usage, security and governance, including Google Cloud. The licence file is Elastic License 2.0, which is not OSI-approved. Also listed in Awesome Craft AWS. This snapshot last saw a push on 2026-09-10. ![Stars](https://img.shields.io/github/stars/mlabouardy/komiser?style=flat-square&label=%E2%AD%90)
- [Prowler](https://github.com/prowler-cloud/prowler) - An open-source cloud security tool that automates security and compliance checks across cloud environments, including Google Cloud. Also listed in Awesome Craft Cybersecurity and Awesome Craft AWS. ![Stars](https://img.shields.io/github/stars/prowler-cloud/prowler?style=flat-square&label=%E2%AD%90)
- [ScoutSuite](https://github.com/nccgroup/ScoutSuite) - A multi-cloud security auditing tool that covers Google Cloud. The licence file is GPL-2.0. Also listed in Awesome Craft AWS. This snapshot last saw a push on 2024-05-10. Stale: last push 2025-09-23, more than 12 months before 2026-11-30. ![Stars](https://img.shields.io/github/stars/nccgroup/ScoutSuite?style=flat-square&label=%E2%AD%90)

## Learning and documentation

Official sample applications and documentation repositories for Google Cloud products, including the Online Boutique and Bank of Anthos demos.

- [Bank of Anthos](https://github.com/GoogleCloudPlatform/bank-of-anthos) - A retail-banking sample application that showcases Kubernetes and Google Cloud. This snapshot last saw a push on 2026-09-18. ![Stars](https://img.shields.io/github/stars/GoogleCloudPlatform/bank-of-anthos?style=flat-square&label=%E2%AD%90)
- [Cloud Builders](https://github.com/GoogleCloudPlatform/cloud-builders) - Builder images and examples commonly used with Google Cloud Build. ![Stars](https://img.shields.io/github/stars/GoogleCloudPlatform/cloud-builders?style=flat-square&label=%E2%AD%90)
- [Go samples](https://github.com/GoogleCloudPlatform/golang-samples) - Sample apps and code written for Google Cloud in the Go programming language. ![Stars](https://img.shields.io/github/stars/GoogleCloudPlatform/golang-samples?style=flat-square&label=%E2%AD%90)
- [Java samples](https://github.com/GoogleCloudPlatform/java-docs-samples) - Official sample code for Google Cloud products, written in Java. ![Stars](https://img.shields.io/github/stars/GoogleCloudPlatform/java-docs-samples?style=flat-square&label=%E2%AD%90)
- [Node.js samples](https://github.com/GoogleCloudPlatform/nodejs-docs-samples) - Official sample code for Google Cloud Platform products, written in Node.js. ![Stars](https://img.shields.io/github/stars/GoogleCloudPlatform/nodejs-docs-samples?style=flat-square&label=%E2%AD%90)
- [Online Boutique](https://github.com/GoogleCloudPlatform/microservices-demo) - A sample cloud-first application with 10 microservices, used to showcase Kubernetes, Istio and gRPC. ![Stars](https://img.shields.io/github/stars/GoogleCloudPlatform/microservices-demo?style=flat-square&label=%E2%AD%90)
- [Python samples](https://github.com/GoogleCloudPlatform/python-docs-samples) - Official sample code for Google Cloud products, written in Python. ![Stars](https://img.shields.io/github/stars/GoogleCloudPlatform/python-docs-samples?style=flat-square&label=%E2%AD%90)
- [Training Data Analyst](https://github.com/GoogleCloudPlatform/training-data-analyst) - Labs and notebooks used in Google Cloud training courses for data analysts and related roles. ![Stars](https://img.shields.io/github/stars/GoogleCloudPlatform/training-data-analyst?style=flat-square&label=%E2%AD%90)

## Related lists

Other lists in the Awesome Craft series:

- [Awesome Craft](https://github.com/EdisonTKPcom/Awesome-Craft) - A curated list of open-source, self-hostable alternatives to popular SaaS tools.
- [Awesome Craft 3DPrinting](https://github.com/EdisonTKPcom/Awesome-Craft-3DPrinting) - A curated list of open-source 3D printing tools, including slicers, firmware, printer hosts, CAD and model tools, mesh repair, printer designs, resin tools and AI print-failure detection.
- [Awesome Craft Agents](https://github.com/EdisonTKPcom/Awesome-Craft-Agents) - A curated list of open-source chat apps, coding agents, code editors, self-hosted agent bots, multi-agent orchestration, agent tools for computer use and scraping, security agents, workflow automation and image-generation UIs.
- [Awesome Craft AI](https://github.com/EdisonTKPcom/Awesome-Craft-AI) - A curated list of open-source, self-hostable AI runtimes, servers, Hugging Face libraries and related infrastructure.
- [Awesome Craft AWS](https://github.com/EdisonTKPcom/Awesome-Craft-AWS) - A curated list of open-source tools for Amazon Web Services, including official SDKs and CLIs, infrastructure as code, local emulators, EKS and container tools, serverless frameworks, AI tooling, cost and FinOps utilities, security posture tools and learning material.
- [Awesome Craft Azure](https://github.com/EdisonTKPcom/Awesome-Craft-Azure) - A curated list of open-source tools for Microsoft Azure, including official SDKs and CLIs, Bicep and ARM tooling, Terraform and Pulumi providers, AKS and container tools, Functions and local emulators, cost and security tooling and learning material.
- [Awesome Craft Bitcoin](https://github.com/EdisonTKPcom/Awesome-Craft-Bitcoin) - A curated list of open-source Bitcoin full nodes, Lightning implementations, wallets, libraries, explorers, hardware-wallet firmware and self-hosted node operating systems.
- [Awesome Craft BSC](https://github.com/EdisonTKPcom/Awesome-Craft-BSC) - A curated list of verified open-source clients, SDKs, dev tools and protocol code for BNB Smart Chain and opBNB.
- [Awesome Craft Canva](https://github.com/EdisonTKPcom/Awesome-Craft-Canva) - A curated list of open-source tools in the Canva ecosystem, including official Apps SDK and Connect API starter kits, Canva CLI and n8n tooling, agent skills and MCP clients, community Connect API integrations, and open-source design editors, canvas libraries and programmatic graphics tools.
- [Awesome Craft ClickUp](https://github.com/EdisonTKPcom/Awesome-Craft-ClickUp) - A curated list of open-source ClickUp tools, including API clients, CLIs, MCP servers and self-hosted project-management alternatives.
- [Awesome Craft CodeGen](https://github.com/EdisonTKPcom/Awesome-Craft-CodeGen) - A curated list of open-source code-generation tools, including open code models, DeepSeek models and tooling, coding harnesses, app and UI generators, IDE assistants, review and test generators, local serving, benchmarks and prompt collections.
- [Awesome Craft Copilot](https://github.com/EdisonTKPcom/Awesome-Craft-Copilot) - A curated list of open-source tools for Microsoft 365 Copilot, including the Agents Toolkit, declarative agents, Copilot Studio, Graph connectors, the Agents SDK, samples and prompt libraries.
- [Awesome Craft Creative](https://github.com/EdisonTKPcom/Awesome-Craft-Creative) - A curated list of open-source creative apps, including the storytold Craft App Suite and tools for photo, video, animation, 3D, audio and design.
- [Awesome Craft CUDA](https://github.com/EdisonTKPcom/Awesome-Craft-CUDA) - A curated list of open-source CUDA and GPU-programming tools, including NVIDIA open libraries and samples, kernel DSLs and compilers, attention and LLM kernels, Python GPU computing, profiling and debugging, portability projects, containers and cluster tools, and learning material.
- [Awesome Craft Cybersecurity](https://github.com/EdisonTKPcom/Awesome-Craft-Cybersecurity) - A curated list of open-source cybersecurity tools, including recon and scanning, web app testing, vulnerability and secrets scanning, SIEM and detection, network monitoring and IDS, cloud and container security, forensics, threat intelligence and AI security.
- [Awesome Craft Databricks](https://github.com/EdisonTKPcom/Awesome-Craft-Databricks) - A curated list of open-source tools in the Databricks ecosystem, including Apache Spark and Delta Lake, Unity Catalog, MLflow, Mosaic training libraries, official SDKs and CLIs, SQL connectors, Terraform and dbt tooling, Databricks Labs utilities, and lakehouse interop projects.
- [Awesome Craft DeepSeek](https://github.com/EdisonTKPcom/Awesome-Craft-DeepSeek) - A curated list of official DeepSeek repositories and open-source harnesses, serving engines, eval tools and fine-tuning stacks that work with DeepSeek models.
- [Awesome Craft DesignSystem](https://github.com/EdisonTKPcom/Awesome-Craft-DesignSystem) - A curated list of open-source design-system tools, including design editors and Figma alternatives, component libraries, company design systems, design tokens, documentation workshops, Figma API and MCP tools, AI design-to-code agents and accessibility linters.
- [Awesome Craft DevOps](https://github.com/EdisonTKPcom/Awesome-Craft-DevOps) - A curated list of open-source, self-hostable alternatives to popular DevOps and hosting SaaS tools.
- [Awesome Craft DNA](https://github.com/EdisonTKPcom/Awesome-Craft-DNA) - A curated list of open-source tools for DNA, genomics and synthetic biology.
- [Awesome Craft Dynamics365](https://github.com/EdisonTKPcom/Awesome-Craft-Dynamics365) - A curated list of open-source tools for Microsoft Dynamics 365, Dataverse and Power Platform, including admin toolboxes, PCF controls, CLI and ALM, SDKs, testing, starter kits and data migration.
- [Awesome Craft Ethereum](https://github.com/EdisonTKPcom/Awesome-Craft-Ethereum) - A curated list of verified open-source Ethereum clients, SDKs, dev frameworks, wallets and security tools.
- [Awesome Craft EV](https://github.com/EdisonTKPcom/Awesome-Craft-EV) - A curated list of open-source software and hardware for electric vehicles and charging.
- [Awesome Craft Gemini](https://github.com/EdisonTKPcom/Awesome-Craft-Gemini) - A curated list of open-source tools around Google Gemini and NotebookLM, including official CLIs and SDKs, cookbooks, the Agent Development Kit, NotebookLM alternatives, podcast generators and unofficial NotebookLM tooling.
- [Awesome Craft GitHub](https://github.com/EdisonTKPcom/Awesome-Craft-GitHub) - A curated list of open-source tools for GitHub and GitHub Copilot, including the gh CLI and extensions, GitHub Actions, Octokit SDKs, the GitHub MCP server, Copilot SDK and CLI, prompt collections, Copilot alternatives, Probot apps, self-hosted runners and GitHub Pages tooling.
- [Awesome Craft GTA6](https://github.com/EdisonTKPcom/Awesome-Craft-GTA6) - A curated list of open-source tools around Grand Theft Auto, centred on the GTA V and RAGE-engine ecosystem that later GTA VI PC tooling may build on, including script hooks and SDKs, FiveM and roleplay frameworks, RAGE asset tools, map and data projects, loaders and learning material.
- [Awesome Craft Hardware](https://github.com/EdisonTKPcom/Awesome-Craft-Hardware) - A curated list of open-source tools for PCB, FPGA, ASIC and chip design.
- [Awesome Craft HomeRobot](https://github.com/EdisonTKPcom/Awesome-Craft-HomeRobot) - A curated list of open-source home robots, centred on robot vacuums, including open vacuum builds, cloud-free firmware and local control for vacuums you own, Home Assistant integrations and map cards, ROS 2 home navigation, mobile manipulators and lawn-mower robots.
- [Awesome Craft Hyperliquid](https://github.com/EdisonTKPcom/Awesome-Craft-Hyperliquid) - A curated list of verified open-source SDKs, node tools, analytics and community libraries for the Hyperliquid ecosystem.
- [Awesome Craft Hyperloop](https://github.com/EdisonTKPcom/Awesome-Craft-Hyperloop) - A curated list of open-source hyperloop student-pod software, control and BMS firmware, levitation and propulsion models, and related simulation tools.
- [Awesome Craft ImageGen](https://github.com/EdisonTKPcom/Awesome-Craft-ImageGen) - A curated list of open-source image generation tools, including open models, local UIs, libraries, LoRA trainers, ControlNet and editing, upscaling, ComfyUI node packs, and serving and acceleration.
- [Awesome Craft Jarvis](https://github.com/EdisonTKPcom/Awesome-Craft-Jarvis) - A curated list of open-source tools to run a personal JARVIS-style AI assistant locally, including dashboards, agent runtimes, voice, MCP connections and memory.
- [Awesome Craft macOS](https://github.com/EdisonTKPcom/Awesome-Craft-macOS) - A curated list of open-source macOS apps and tools, including window managers, menu bar utilities, launchers, package managers, terminals, system utilities, media tools, virtualization, Swift development and privacy tools.
- [Awesome Craft Malaysia](https://github.com/EdisonTKPcom/Awesome-Craft-Malaysia) - A curated list of open-source tools useful to Malaysian SMEs, with verified MyInvois support called out separately.
- [Awesome Craft Mars](https://github.com/EdisonTKPcom/Awesome-Craft-Mars) - A curated list of open-source tools and open data for Mars missions and settlement planning.
- [Awesome Craft Microsoft365](https://github.com/EdisonTKPcom/Awesome-Craft-Microsoft365) - A curated list of open-source tools for Microsoft 365, including Microsoft Graph SDKs and CLI, PnP tooling, Teams and SharePoint development, identity and Exchange utilities, and community samples.
- [Awesome Craft Monday](https://github.com/EdisonTKPcom/Awesome-Craft-Monday) - A curated list of open-source monday.com tools, including official SDKs and CLIs, the apps framework and examples, MCP servers, integrations, and self-hosted board and project-management alternatives.
- [Awesome Craft Neuralink](https://github.com/EdisonTKPcom/Awesome-Craft-Neuralink) - A curated list of open-source tools adjacent to intracortical brain-computer interfaces, including spike sorting, neural decoding, data standards and open recording hardware.
- [Awesome Craft Neuro](https://github.com/EdisonTKPcom/Awesome-Craft-Neuro) - A curated list of open-source tools for brain-computer interfaces, electrophysiology and neurotechnology.
- [Awesome Craft Notion](https://github.com/EdisonTKPcom/Awesome-Craft-Notion) - A curated list of open-source Notion tools, including official SDKs, MCP servers, exporters, renderers and self-hosted wiki and workspace alternatives.
- [Awesome Craft PersonalFinance](https://github.com/EdisonTKPcom/Awesome-Craft-PersonalFinance) - A curated list of open-source personal-finance tools, including budgeting and money trackers, plain-text and double-entry bookkeeping, investment and portfolio trackers, mortgage and housing calculators, shared expenses, tax helpers and rental management.
- [Awesome Craft QuantumComputing](https://github.com/EdisonTKPcom/Awesome-Craft-QuantumComputing) - A curated list of open-source quantum computing tools, including SDKs, simulators, compilers, error-correction libraries, quantum chemistry packages and learning repositories.
- [Awesome Craft Robotics](https://github.com/EdisonTKPcom/Awesome-Craft-Robotics) - A curated list of open-source robotics software and hardware, including Microduck, Unitree SDKs, open humanoids, arms, simulation and middleware.
- [Awesome Craft Salesforce](https://github.com/EdisonTKPcom/Awesome-Craft-Salesforce) - A curated list of open-source tools for Salesforce development, including CLI and DX tools, Lightning Web Components, Apex frameworks, DevOps and CI, data tools, client libraries and AI integrations.
- [Awesome Craft SAP](https://github.com/EdisonTKPcom/Awesome-Craft-SAP) - A curated list of open-source tools for SAP landscapes, including ABAP tooling, CAP plugins, OpenUI5 and Fiori tools, BTP SDKs, connectors, testing, CI/CD and community samples.
- [Awesome Craft SecondBrain](https://github.com/EdisonTKPcom/Awesome-Craft-SecondBrain) - A curated list of open-source tools for a personal second brain, including knowledge apps, LLM memory layers, RAG over notes, capture tools, MCP servers and knowledge graphs.
- [Awesome Craft Solana](https://github.com/EdisonTKPcom/Awesome-Craft-Solana) - A curated list of verified open-source Solana clients, SDKs, frameworks, explorers and program libraries.
- [Awesome Craft Space](https://github.com/EdisonTKPcom/Awesome-Craft-Space) - A curated list of open-source tools for spaceflight and rockets, covering orbit simulation, telemetry, launch data and more.
- [Awesome Craft Spark](https://github.com/EdisonTKPcom/Awesome-Craft-Spark) - A curated list of open-source natural-language prompt-to-app builders in the spirit of the retired GitHub Spark, including local and in-browser builders, self-hosted builder platforms, artifact and UI generators, archived legacy generators, and the sandboxes and runtimes they run on.
- [Awesome Craft Starlink](https://github.com/EdisonTKPcom/Awesome-Craft-Starlink) - A curated list of open-source tools for Starlink and other LEO satellite internet systems.
- [Awesome Craft Steam](https://github.com/EdisonTKPcom/Awesome-Craft-Steam) - A curated list of open-source tools around the Steam platform and PC gaming, including Proton and Wine compatibility, Steam Deck and SteamOS, library tools, Steamworks wrappers, the Steam Web API, dedicated servers, workshop modding and overlays.
- [Awesome Craft UFO](https://github.com/EdisonTKPcom/Awesome-Craft-UFO) - A curated list of open-source tools for sky observation and UAP-related data work, including all-sky cameras, meteor and fireball detection, aircraft and satellite identification, and planetarium software.
- [Awesome Craft Video](https://github.com/EdisonTKPcom/Awesome-Craft-Video) - A curated list of open-source video-making tools, including programmatic video, short-video automation, captions, FFmpeg tooling, cutting and assembly, screen recording and motion-graphics runtimes.
- [Awesome Craft VideoGen](https://github.com/EdisonTKPcom/Awesome-Craft-VideoGen) - A curated list of open-source video generation tools, including open text-to-video and image-to-video models, portrait animation, ComfyUI video workflows, video LoRA training, interpolation and upscaling, acceleration and evaluation.
- [Awesome Craft Web3](https://github.com/EdisonTKPcom/Awesome-Craft-Web3) - A curated list of open-source DEX protocol code, self-custody software, indexers, frameworks and Blockchain infrastructure.


## Star history

[![Star History Chart](https://api.star-history.com/chart?repos=EdisonTKPcom/Awesome-Craft-GCP&amp;type=Date)](https://www.star-history.com/#EdisonTKPcom/Awesome-Craft-GCP&Date)

## Contributing

Contributions welcome! Read the [contribution guidelines](contributing.md) first.

<div align="center">

If this list helped you find a tool, give it a ⭐ so others can find it.

</div>
