#!/usr/bin/env python3
import csv
import urllib.parse as U
from pathlib import Path

ROOT = Path(__file__).resolve().parent
S = {}
for r in csv.reader((ROOT / "stats.tsv").open(), delimiter="\t"):
    stars = int(r[1]) if len(r) > 1 and r[1] != "" else None
    forks = int(r[2]) if len(r) > 2 and r[2] != "" else None
    lic = r[3] if len(r) > 3 and r[3] else "none"
    if lic.lower() in ("not specified", "unknown"):
        lic = "none"
    S[r[0]] = {
        "stars": stars,
        "forks": forks,
        "lic": lic,
        "lang": r[4] if len(r) > 4 and r[4] else "none",
        "push": r[5] if len(r) > 5 else "",
        "archived": (r[6] == "1") if len(r) > 6 else False,
    }

LICNAME = {"NOASSERTION": "Custom", "none": "None", "OTHER": "Custom"}
AS = "2026-11-20"
ACTIVE_SINCE = "2026-10-21"

RELATED_ALL = [
    ('Awesome Craft', 'Awesome-Craft', 'A curated list of open-source, self-hostable alternatives to popular SaaS tools.'),
    ('Awesome Craft 3DPrinting', 'Awesome-Craft-3DPrinting', 'A curated list of open-source 3D printing tools, including slicers, firmware, printer hosts, CAD and model tools, mesh repair, printer designs, resin tools and AI print-failure detection.'),
    ('Awesome Craft Agents', 'Awesome-Craft-Agents', 'A curated list of open-source chat apps, coding agents, code editors, self-hosted agent bots, multi-agent orchestration, agent tools for computer use and scraping, security agents, workflow automation and image-generation UIs.'),
    ('Awesome Craft AI', 'Awesome-Craft-AI', 'A curated list of open-source, self-hostable AI runtimes, servers, Hugging Face libraries and related infrastructure.'),
    ('Awesome Craft AWS', 'Awesome-Craft-AWS', 'A curated list of open-source tools for Amazon Web Services, including official SDKs and CLIs, infrastructure as code, local emulators, EKS and container tools, serverless frameworks, AI tooling, cost and FinOps utilities, security posture tools and learning material.'),
    ('Awesome Craft Azure', 'Awesome-Craft-Azure', 'A curated list of open-source tools for Microsoft Azure, including official SDKs and CLIs, Bicep and ARM tooling, Terraform and Pulumi providers, AKS and container tools, Functions and local emulators, cost and security tooling and learning material.'),
    ('Awesome Craft BSC', 'Awesome-Craft-BSC', 'A curated list of verified open-source clients, SDKs, dev tools and protocol code for BNB Smart Chain and opBNB.'),
    ('Awesome Craft CodeGen', 'Awesome-Craft-CodeGen', 'A curated list of open-source code-generation tools, including open code models, DeepSeek models and tooling, coding harnesses, app and UI generators, IDE assistants, review and test generators, local serving, benchmarks and prompt collections.'),
    ('Awesome Craft Copilot', 'Awesome-Craft-Copilot', 'A curated list of open-source tools for Microsoft 365 Copilot, including the Agents Toolkit, declarative agents, Copilot Studio, Graph connectors, the Agents SDK, samples and prompt libraries.'),
    ('Awesome Craft Creative', 'Awesome-Craft-Creative', 'A curated list of open-source creative apps, including the storytold Craft App Suite and tools for photo, video, animation, 3D, audio and design.'),
    ('Awesome Craft CUDA', 'Awesome-Craft-CUDA', 'A curated list of open-source CUDA and GPU-programming tools, including NVIDIA open libraries and samples, kernel DSLs and compilers, attention and LLM kernels, Python GPU computing, profiling and debugging, portability projects, containers and cluster tools, and learning material.'),
    ('Awesome Craft Cybersecurity', 'Awesome-Craft-Cybersecurity', 'A curated list of open-source cybersecurity tools, including recon and scanning, web app testing, vulnerability and secrets scanning, SIEM and detection, network monitoring and IDS, cloud and container security, forensics, threat intelligence and AI security.'),
    ('Awesome Craft DeepSeek', 'Awesome-Craft-DeepSeek', 'A curated list of official DeepSeek repositories and open-source harnesses, serving engines, eval tools and fine-tuning stacks that work with DeepSeek models.'),
    ('Awesome Craft DesignSystem', 'Awesome-Craft-DesignSystem', 'A curated list of open-source design-system tools, including design editors and Figma alternatives, component libraries, company design systems, design tokens, documentation workshops, Figma API and MCP tools, AI design-to-code agents and accessibility linters.'),
    ('Awesome Craft DevOps', 'Awesome-Craft-DevOps', 'A curated list of open-source, self-hostable alternatives to popular DevOps and hosting SaaS tools.'),
    ('Awesome Craft DNA', 'Awesome-Craft-DNA', 'A curated list of open-source tools for DNA, genomics and synthetic biology.'),
    ('Awesome Craft Dynamics365', 'Awesome-Craft-Dynamics365', 'A curated list of open-source tools for Microsoft Dynamics 365, Dataverse and Power Platform, including admin toolboxes, PCF controls, CLI and ALM, SDKs, testing, starter kits and data migration.'),
    ('Awesome Craft Ethereum', 'Awesome-Craft-Ethereum', 'A curated list of verified open-source Ethereum clients, SDKs, dev frameworks, wallets and security tools.'),
    ('Awesome Craft EV', 'Awesome-Craft-EV', 'A curated list of open-source software and hardware for electric vehicles and charging.'),
    ('Awesome Craft GCP', 'Awesome-Craft-GCP', 'A curated list of open-source tools for Google Cloud, including official client libraries, Terraform and Pulumi providers, the Cloud Foundation Toolkit, GKE and container tools, local emulators, Functions Framework and Cloud Run samples, data and BigQuery tools, Vertex AI and MCP tooling, security and FinOps utilities and learning material.'),
    ('Awesome Craft Gemini', 'Awesome-Craft-Gemini', 'A curated list of open-source tools around Google Gemini and NotebookLM, including official CLIs and SDKs, cookbooks, the Agent Development Kit, NotebookLM alternatives, podcast generators and unofficial NotebookLM tooling.'),
    ('Awesome Craft GitHub', 'Awesome-Craft-GitHub', 'A curated list of open-source tools for GitHub and GitHub Copilot, including the gh CLI and extensions, GitHub Actions, Octokit SDKs, the GitHub MCP server, Copilot SDK and CLI, prompt collections, Copilot alternatives, Probot apps, self-hosted runners and GitHub Pages tooling.'),
    ('Awesome Craft GTA6', 'Awesome-Craft-GTA6', 'A curated list of open-source tools around Grand Theft Auto, centred on the GTA V and RAGE-engine ecosystem that later GTA VI PC tooling may build on, including script hooks and SDKs, FiveM and roleplay frameworks, RAGE asset tools, map and data projects, loaders and learning material.'),
    ('Awesome Craft Hardware', 'Awesome-Craft-Hardware', 'A curated list of open-source tools for PCB, FPGA, ASIC and chip design.'),
    ('Awesome Craft Hyperliquid', 'Awesome-Craft-Hyperliquid', 'A curated list of verified open-source SDKs, node tools, analytics and community libraries for the Hyperliquid ecosystem.'),
    ('Awesome Craft ImageGen', 'Awesome-Craft-ImageGen', 'A curated list of open-source image generation tools, including open models, local UIs, libraries, LoRA trainers, ControlNet and editing, upscaling, ComfyUI node packs, and serving and acceleration.'),
    ('Awesome Craft Jarvis', 'Awesome-Craft-Jarvis', 'A curated list of open-source tools to run a personal JARVIS-style AI assistant locally, including dashboards, agent runtimes, voice, MCP connections and memory.'),
    ('Awesome Craft macOS', 'Awesome-Craft-macOS', 'A curated list of open-source macOS apps and tools, including window managers, menu bar utilities, launchers, package managers, terminals, system utilities, media tools, virtualization, Swift development and privacy tools.'),
    ('Awesome Craft Malaysia', 'Awesome-Craft-Malaysia', 'A curated list of open-source tools useful to Malaysian SMEs, with verified MyInvois support called out separately.'),
    ('Awesome Craft Mars', 'Awesome-Craft-Mars', 'A curated list of open-source tools and open data for Mars missions and settlement planning.'),
    ('Awesome Craft Microsoft365', 'Awesome-Craft-Microsoft365', 'A curated list of open-source tools for Microsoft 365, including Microsoft Graph SDKs and CLI, PnP tooling, Teams and SharePoint development, identity and Exchange utilities, and community samples.'),
    ('Awesome Craft Neuro', 'Awesome-Craft-Neuro', 'A curated list of open-source tools for brain-computer interfaces, electrophysiology and neurotechnology.'),
    ('Awesome Craft Robotics', 'Awesome-Craft-Robotics', 'A curated list of open-source robotics software and hardware, including Microduck, Unitree SDKs, open humanoids, arms, simulation and middleware.'),
    ('Awesome Craft Salesforce', 'Awesome-Craft-Salesforce', 'A curated list of open-source tools for Salesforce development, including CLI and DX tools, Lightning Web Components, Apex frameworks, DevOps and CI, data tools, client libraries and AI integrations.'),
    ('Awesome Craft SAP', 'Awesome-Craft-SAP', 'A curated list of open-source tools for SAP landscapes, including ABAP tooling, CAP plugins, OpenUI5 and Fiori tools, BTP SDKs, connectors, testing, CI/CD and community samples.'),
    ('Awesome Craft SecondBrain', 'Awesome-Craft-SecondBrain', 'A curated list of open-source tools for a personal second brain, including knowledge apps, LLM memory layers, RAG over notes, capture tools, MCP servers and knowledge graphs.'),
    ('Awesome Craft Solana', 'Awesome-Craft-Solana', 'A curated list of verified open-source Solana clients, SDKs, frameworks, explorers and program libraries.'),
    ('Awesome Craft Space', 'Awesome-Craft-Space', 'A curated list of open-source tools for spaceflight and rockets, covering orbit simulation, telemetry, launch data and more.'),
    ('Awesome Craft Starlink', 'Awesome-Craft-Starlink', 'A curated list of open-source tools for Starlink and other LEO satellite internet systems.'),
    ('Awesome Craft Steam', 'Awesome-Craft-Steam', 'A curated list of open-source tools around the Steam platform and PC gaming, including Proton and Wine compatibility, Steam Deck and SteamOS, library tools, Steamworks wrappers, the Steam Web API, dedicated servers, workshop modding and overlays.'),
    ('Awesome Craft Video', 'Awesome-Craft-Video', 'A curated list of open-source video-making tools, including programmatic video, short-video automation, captions, FFmpeg tooling, cutting and assembly, screen recording and motion-graphics runtimes.'),
    ('Awesome Craft VideoGen', 'Awesome-Craft-VideoGen', 'A curated list of open-source video generation tools, including open text-to-video and image-to-video models, portrait animation, ComfyUI video workflows, video LoRA training, interpolation and upscaling, acceleration and evaluation.'),
    ('Awesome Craft Web3', 'Awesome-Craft-Web3', 'A curated list of open-source DEX protocol code, self-custody software, indexers, frameworks and Blockchain infrastructure.'),
]

TITLE = "Awesome Craft GCP"
SLUG = "Awesome-Craft-GCP"
TAGLINE = "A curated list of open-source tools for Google Cloud, including official client libraries, Terraform and Pulumi providers, the Cloud Foundation Toolkit, GKE and container tools, local emulators, Functions Framework and Cloud Run samples, data and BigQuery tools, Vertex AI and MCP tooling, security and FinOps utilities and learning material."
SVG = "craft-gcp.svg"
SVG_ALT = "Pixel-art teal pipeline-room with data pipes, a query grid and compute cubes on a workbench, labelled CRAFT GCP"
LEAD = (
    "Google Cloud itself is a proprietary cloud platform and is not an entry. The gcloud CLI shipped in the Google "
    "Cloud SDK is a Google distribution and is not listed as an open-source project; open client libraries, GitHub "
    "Actions that install or authenticate gcloud, and related tools are. This list covers those official client "
    "libraries, infrastructure-as-code tools, GKE and container tooling, local emulators, Functions Framework and "
    "Cloud Run samples, data and BigQuery tools, Vertex AI and MCP tooling, security and FinOps utilities, and "
    "learning material. Agent Development Kit and the Vertex AI Python SDK are listed in Awesome Craft Gemini; this "
    "list points to them rather than repeating those entries. Offensive security tools are marked for authorized "
    "testing only. Every GitHub entry below was checked on 2026-11-20."
)

LICENCE_NOTE = (
    "Read each project licence before you use it. Mixed-licence repositories, non-OSI licences, source-available "
    "or open-core projects, and tools that depend on proprietary Google Cloud APIs or accounts are flagged in the entry text."
)

C = [
    (
        "Client libraries and CLIs",
        None,
        [
            (
                "Google Cloud C++ Client Libraries",
                "googleapis/google-cloud-cpp",
                "Idiomatic C++ client libraries for Google Cloud services",
            ),
            (
                "Google Cloud Client Libraries for .NET",
                "googleapis/google-cloud-dotnet",
                "Idiomatic .NET client libraries for Google Cloud services",
            ),
            (
                "Google Cloud Client Libraries for Go",
                "googleapis/google-cloud-go",
                "Idiomatic Go client libraries for Google Cloud services",
            ),
            (
                "Google Cloud Client Libraries for Java",
                "googleapis/google-cloud-java",
                "Idiomatic Java client libraries for Google Cloud services",
            ),
            (
                "Google Cloud Client Libraries for Node.js",
                "googleapis/google-cloud-node",
                "Idiomatic Node.js client libraries for Google Cloud services",
            ),
            (
                "Google Cloud Client Libraries for PHP",
                "googleapis/google-cloud-php",
                "Idiomatic PHP client libraries for Google Cloud services",
            ),
            (
                "Google Cloud Client Libraries for Python",
                "googleapis/google-cloud-python",
                "Idiomatic Python client libraries for Google Cloud services. The earlier googleapis/python-bigquery repository is archived; its README states that the BigQuery client now lives in this monorepo",
            ),
            (
                "Google Cloud Client Libraries for Ruby",
                "googleapis/google-cloud-ruby",
                "Idiomatic Ruby client libraries for Google Cloud services",
            ),
            (
                "Google GitHub Actions auth",
                "google-github-actions/auth",
                "A GitHub Action for authenticating to Google Cloud. This snapshot last saw a push on 2026-07-29",
            ),
            (
                "gsutil",
                "GoogleCloudPlatform/gsutil",
                "A Python command-line tool for accessing Google Cloud Storage, including bucket and object management. The README states that gsutil is a legacy Cloud Storage CLI, is minimally maintained, and is no longer the recommended CLI, and that gcloud storage commands in the Google Cloud CLI should be used instead",
            ),
            (
                "setup-gcloud",
                "google-github-actions/setup-gcloud",
                "A GitHub Action for installing and configuring the gcloud CLI. The gcloud CLI itself is a Google Cloud SDK distribution and is not listed as an open-source project. This snapshot last saw a push on 2026-04-07",
            ),
        ],
    ),
    (
        "Infrastructure as code",
        None,
        [
            (
                "Cloud Foundation Fabric",
                "GoogleCloudPlatform/cloud-foundation-fabric",
                "End-to-end modular samples and a landing-zone toolkit for Terraform on Google Cloud",
            ),
            (
                "Cloud Foundation Toolkit",
                "GoogleCloudPlatform/cloud-foundation-toolkit",
                "A toolkit that publishes Google Cloud best practices as code",
            ),
            (
                "Config Connector",
                "GoogleCloudPlatform/k8s-config-connector",
                "A Kubernetes add-on for managing Google Cloud resources through Kubernetes APIs",
            ),
            (
                "Pulumi GCP",
                "pulumi/pulumi-gcp",
                "A Pulumi resource package that provides multi-language access to Google Cloud Platform",
            ),
            (
                "Terraform Google Project Factory",
                "terraform-google-modules/terraform-google-project-factory",
                "A Terraform module that creates an opinionated Google Cloud project using Shared VPC, IAM and Google Cloud APIs. This snapshot last saw a push on 2026-09-30",
            ),
            (
                "Terraform Google provider",
                "hashicorp/terraform-provider-google",
                "The Terraform provider for Google Cloud Platform. The licence file is MPL-2.0",
            ),
            (
                "Terraformer",
                "GoogleCloudPlatform/terraformer",
                "A CLI that generates Terraform configuration and state from existing infrastructure (reverse Terraform). The README states that the project is no longer maintained and is deprecated, that this is not an official Google product, and that the repository was archived on 16 March 2026. This repository is archived. This snapshot last saw a push on 2026-03-16",
            ),
        ],
    ),
    (
        "GKE and container tools",
        None,
        [
            (
                "container-structure-test",
                "GoogleContainerTools/container-structure-test",
                "A tool for validating the structure of container images. This snapshot last saw a push on 2026-04-15",
            ),
            (
                "Distroless",
                "GoogleContainerTools/distroless",
                "Language-focused container images that contain only an application and its runtime dependencies, without a package manager, shell or other programs found in a standard Linux distribution",
            ),
            (
                "go-containerregistry",
                "google/go-containerregistry",
                "A Go library and CLIs for working with container registries",
            ),
            (
                "Kaniko",
                "GoogleContainerTools/kaniko",
                "A tool for building container images from a Dockerfile inside a container or Kubernetes cluster, without depending on a Docker daemon. The README states that the project is archived and no longer developed or maintained, and that kaniko is not an officially supported Google product. This repository is archived. This snapshot last saw a push on 2025-06-03",
            ),
            (
                "ko",
                "ko-build/ko",
                "A tool for building and deploying Go applications as container images",
            ),
            (
                "Skaffold",
                "GoogleContainerTools/skaffold",
                "A tool for repeatable Kubernetes development, including building, pushing and deploying applications",
            ),
        ],
    ),
    (
        "Local emulators",
        None,
        [
            (
                "fake-gcs-server",
                "fsouza/fake-gcs-server",
                "A Google Cloud Storage emulator and testing library. This snapshot last saw a push on 2026-09-09",
            ),
            (
                "Firebase CLI",
                "firebase/firebase-tools",
                "The Firebase command-line tools, including the Firebase Local Emulator Suite for local development against Firebase and Google Cloud backend services. Firebase itself is a hosted Google product and is not an entry",
            ),
        ],
    ),
    (
        "Serverless and Cloud Run",
        None,
        [
            (
                "Cloud Run samples",
                "GoogleCloudPlatform/cloud-run-samples",
                "Sample applications for Cloud Run. This snapshot last saw a push on 2026-04-20",
            ),
            (
                "Functions Framework for Go",
                "GoogleCloudPlatform/functions-framework-go",
                "A Functions-as-a-Service framework for writing portable Go functions. This snapshot last saw a push on 2025-05-21",
            ),
            (
                "Functions Framework for Java",
                "GoogleCloudPlatform/functions-framework-java",
                "A Functions-as-a-Service framework for writing portable Java functions. This snapshot last saw a push on 2026-08-05",
            ),
            (
                "Functions Framework for Node.js",
                "GoogleCloudPlatform/functions-framework-nodejs",
                "A Functions-as-a-Service framework for writing portable Node.js functions. This snapshot last saw a push on 2026-06-29",
            ),
            (
                "Functions Framework for Python",
                "GoogleCloudPlatform/functions-framework-python",
                "A Functions-as-a-Service framework for writing portable Python functions. This snapshot last saw a push on 2026-07-16",
            ),
            (
                "Google Cloud Buildpacks",
                "GoogleCloudPlatform/buildpacks",
                "Builders and buildpacks designed to run on Google Cloud's container platforms",
            ),
            (
                "Knative Serving",
                "knative/serving",
                "A Kubernetes-based, scale-to-zero, request-driven compute runtime. Cloud Run is a Google Cloud service related to this project; Cloud Run itself is not open source and is not an entry",
            ),
        ],
    ),
    (
        "Data and BigQuery",
        None,
        [
            (
                "Apache Beam",
                "apache/beam",
                "A unified model and SDKs for defining batch and streaming data-parallel processing pipelines, with runners that execute them on distributed backends including Google Cloud Dataflow",
            ),
            (
                "BigQuery Utils",
                "GoogleCloudPlatform/bigquery-utils",
                "Scripts, UDFs, views and other utilities for migration and data-warehouse operations in BigQuery. This snapshot last saw a push on 2026-06-17",
            ),
            (
                "Cloud SQL Auth Proxy",
                "GoogleCloudPlatform/cloud-sql-proxy",
                "A utility for connecting securely to Cloud SQL instances",
            ),
            (
                "Dataform",
                "dataform-co/dataform",
                "A framework for managing SQL-based data operations in BigQuery",
            ),
            (
                "gcsfuse",
                "GoogleCloudPlatform/gcsfuse",
                "A user-space file system for interacting with Google Cloud Storage",
            ),
        ],
    ),
    (
        "AI tools",
        None,
        [
            (
                "ADK for Python",
                "google/adk-python",
                "An open-source, code-first Python framework for building, evaluating and deploying AI agents. Also listed, with the other ADK language ports, in Awesome Craft Gemini",
            ),
            (
                "Generative AI on Google Cloud",
                "GoogleCloudPlatform/generative-ai",
                "Sample code and notebooks for generative AI on Google Cloud, including the Gemini platform",
            ),
            (
                "MCP Toolbox for Databases",
                "googleapis/mcp-toolbox",
                "An open-source MCP server for connecting AI agents, IDEs and applications to enterprise databases. The README states that the repository was previously published as googleapis/genai-toolbox under the name Gen AI Toolbox for Databases",
            ),
            (
                "Vertex AI samples",
                "GoogleCloudPlatform/vertex-ai-samples",
                "Sample notebooks and code for Vertex AI on Google Cloud",
            ),
            (
                "Vertex AI SDK for Python",
                "googleapis/python-aiplatform",
                "The Python SDK for Gemini Enterprise Agent Platform, formerly known as Vertex AI. Also listed in Awesome Craft Gemini",
            ),
        ],
    ),
    (
        "Security and FinOps",
        None,
        [
            (
                "Cloud Custodian",
                "cloud-custodian/cloud-custodian",
                "A rules engine for cloud security, cost optimisation and governance, with policies written in a YAML DSL. Also listed in Awesome Craft AWS",
            ),
            (
                "CloudSploit",
                "aquasecurity/cloudsploit",
                "An open-source project for detecting security risks and misconfigurations in cloud accounts, including Google Cloud. The licence file is GPL-3.0. Also listed in Awesome Craft AWS. This snapshot last saw a push on 2026-09-22",
            ),
            (
                "Forseti Security",
                "forseti-security/forseti-security",
                "A community-driven collection of open-source tools for improving the security of Google Cloud Platform environments. The README's archiving notice states that Google planned to archive the repository by the end of June 2023 and that there would be no additional support from Google. This repository is archived. This snapshot last saw a push on 2023-06-05. The earlier GoogleCloudPlatform/forseti-security URL redirects here",
            ),
            (
                "GCPBucketBrute",
                "RhinoSecurityLabs/GCPBucketBrute",
                "A tool for enumerating Google Cloud Storage buckets. Use only on projects you own or have permission to test. This snapshot last saw a push on 2023-05-26",
            ),
            (
                "Infracost",
                "infracost/infracost",
                "Cloud cost intelligence for engineers, AI coding agents and CI/CD, including Google Cloud estimates. Also listed in Awesome Craft AWS",
            ),
            (
                "Komiser",
                "tailwarden/komiser",
                "An open-source, cloud-agnostic resource manager for analysing and managing cloud cost, usage, security and governance, including Google Cloud. The licence file is Elastic License 2.0, which is not OSI-approved. Also listed in Awesome Craft AWS. This snapshot last saw a push on 2026-09-10",
            ),
            (
                "Prowler",
                "prowler-cloud/prowler",
                "An open-source cloud security tool that automates security and compliance checks across cloud environments, including Google Cloud. Also listed in Awesome Craft Cybersecurity and Awesome Craft AWS",
            ),
            (
                "ScoutSuite",
                "nccgroup/ScoutSuite",
                "A multi-cloud security auditing tool that covers Google Cloud. The licence file is GPL-2.0. Also listed in Awesome Craft AWS. This snapshot last saw a push on 2024-05-10",
            ),
        ],
    ),
    (
        "Learning and documentation",
        None,
        [
            (
                "Bank of Anthos",
                "GoogleCloudPlatform/bank-of-anthos",
                "A retail-banking sample application that showcases Kubernetes and Google Cloud. This snapshot last saw a push on 2026-09-18",
            ),
            (
                "Cloud Builders",
                "GoogleCloudPlatform/cloud-builders",
                "Builder images and examples commonly used with Google Cloud Build",
            ),
            (
                "Go samples",
                "GoogleCloudPlatform/golang-samples",
                "Sample apps and code written for Google Cloud in the Go programming language",
            ),
            (
                "Java samples",
                "GoogleCloudPlatform/java-docs-samples",
                "Official sample code for Google Cloud products, written in Java",
            ),
            (
                "Node.js samples",
                "GoogleCloudPlatform/nodejs-docs-samples",
                "Official sample code for Google Cloud Platform products, written in Node.js",
            ),
            (
                "Online Boutique",
                "GoogleCloudPlatform/microservices-demo",
                "A sample cloud-first application with 10 microservices, used to showcase Kubernetes, Istio and gRPC",
            ),
            (
                "Python samples",
                "GoogleCloudPlatform/python-docs-samples",
                "Official sample code for Google Cloud products, written in Python",
            ),
            (
                "Training Data Analyst",
                "GoogleCloudPlatform/training-data-analyst",
                "Labs and notebooks used in Google Cloud training courses for data analysts and related roles",
            ),
        ],
    ),
]

INTRO = {
    "Client libraries and CLIs": "Official Google Cloud client libraries and related command-line tools. Google Cloud and the gcloud CLI in the Google Cloud SDK are proprietary distributions and are not entries. The setup-gcloud Action installs that CLI. The older standalone python-bigquery repository is archived into the Python monorepo and is not listed separately.",
    "Infrastructure as code": "Tools for defining Google Cloud infrastructure as code. The core Terraform and Pulumi projects are listed in Awesome Craft DevOps; this section keeps the Google providers, Config Connector, and the Cloud Foundation Toolkit and Fabric.",
    "GKE and container tools": "Tools commonly used with Google Kubernetes Engine and Google-origin container workflows. Kubernetes itself is not repeated here. Kaniko is archived and is flagged in the entry.",
    "Local emulators": "Local stand-ins for Google Cloud Storage and the Firebase Local Emulator Suite. The emulator suite ships in the Firebase CLI; Firebase itself is a hosted product and is not listed.",
    "Serverless and Cloud Run": "Portable Functions Framework runtimes, Cloud Run samples, buildpacks, and Knative Serving, the Kubernetes runtime related to Cloud Run. Cloud Run itself is not open source.",
    "Data and BigQuery": "Open-source tools for data processing and BigQuery, including Apache Beam (which has a Dataflow runner), Dataform, Cloud SQL Auth Proxy and gcsfuse.",
    "AI tools": "Sample code and MCP tooling for Vertex AI and Gemini on Google Cloud. Agent Development Kit and the Vertex AI Python SDK are listed in full in Awesome Craft Gemini; the entries here are short pointers. The Gemini CLI and cookbooks also live on that list.",
    "Security and FinOps": "Security posture and cost tools that cover Google Cloud. Several multi-cloud tools are also listed in Awesome Craft AWS, and Prowler is also listed in Awesome Craft Cybersecurity. Forseti Security is archived. Offensive tools are for authorized testing only.",
    "Learning and documentation": "Official sample applications and documentation repositories for Google Cloud products, including the Online Boutique and Bank of Anthos demos.",
}

RELATED = [item for item in RELATED_ALL if item[1] != SLUG]

CATS = []
seen = set()
for n, _, _ in C:
    if n not in seen:
        CATS.append(n)
        seen.add(n)

def k(n):
    if n >= 1e6:
        return f"{n/1e6:.2f}M"
    if n >= 1000:
        return f"{n/1000:.1f}k"
    return str(n)


def anchor(n):
    return n.lower().replace(",", "").replace(" ", "-").replace(":", "")


def fact(text):
    return f'<span class="ev-fact">{text}</span>'


def estimate(text):
    return f'<span class="ev-est">{text}</span>'


def related_section():
    lines = [
        "## Related lists\n",
        "Other lists in the Awesome Craft series:\n",
    ]
    for name, repo, desc in RELATED:
        if not desc.endswith("."):
            desc += "."
        lines.append(f"- [{name}](https://github.com/EdisonTKPcom/{repo}) - {desc}")
    lines.append("")
    return "\n".join(lines) + "\n"


def item_url(repo):
    return f"https://github.com/{repo}"


def star_badge(repo):
    return f"![Stars](https://img.shields.io/github/stars/{repo}?style=flat-square&label=%E2%AD%90)"


tools = []
kind = {}
for n, _, ts in C:
    for t in ts:
        tools.append(t)
        kind[t[1]] = n

missing = [t[1] for t in tools if t[1] not in S]
if missing:
    raise SystemExit(f"missing stats for: {missing}")
repos = [t[1] for t in tools]
dupes = [repo for repo in repos if repos.count(repo) > 1]
if dupes:
    raise SystemExit(f"duplicate repos: {sorted(set(dupes))}")

# Alphabetical check within each category
for n, _, ts in C:
    names = [t[0].lower() for t in ts]
    if names != sorted(names):
        raise SystemExit(f"not alphabetical in {n}: {names}")

starred = [t for t in tools if S[t[1]]["stars"] is not None]
forked = [t for t in tools if S[t[1]]["forks"] is not None]
tot = sum(S[t[1]]["stars"] for t in starred)
forks = sum(S[t[1]]["forks"] for t in forked)
langs = sorted({S[t[1]]["lang"] for t in tools if S[t[1]]["lang"] not in ("", "none")})
dated = [t for t in tools if S[t[1]]["push"]]
active = sum(1 for t in dated if S[t[1]]["push"] >= ACTIVE_SINCE)
n_cats = len(CATS)
no_stars = [t[1] for t in tools if S[t[1]]["stars"] is None]
no_forks = [t[1] for t in tools if S[t[1]]["forks"] is None]
no_push = [t[1] for t in tools if not S[t[1]]["push"]]
archived = [t for t in tools if S[t[1]]["archived"]]

o = []
o.append(
    f"""<div align="center">

# {TITLE} [![Awesome](https://awesome.re/badge.svg)](https://awesome.re)

> {TAGLINE}

<img src="assets/{SVG}" alt="{SVG_ALT}" width="100%">

![Tools](https://img.shields.io/badge/tools-{len(tools)}-6366f1?style=for-the-badge)
[![Categories](https://img.shields.io/badge/categories-{n_cats}-0ea5e9?style=for-the-badge)](#contents)
[![Combined stars](https://img.shields.io/badge/combined_stars-{k(tot)}-f59e0b?style=for-the-badge&logo=github)](#-leaderboard)
[![Stars](https://img.shields.io/github/stars/EdisonTKPcom/{SLUG}?style=for-the-badge&color=22c55e)](https://github.com/EdisonTKPcom/{SLUG}/stargazers)
[![Last commit](https://img.shields.io/github/last-commit/EdisonTKPcom/{SLUG}?style=for-the-badge&color=ec4899)](https://github.com/EdisonTKPcom/{SLUG}/commits/main)

</div>

{LEAD}

## Contents
"""
)
o += ["- [Dashboard](#dashboard)"] + [f"- [{n}](#{anchor(n)})" for n in CATS]
o += [
    "- [Related lists](#related-lists)",
    "- [Star history](#star-history)",
]
o.append("\n## Dashboard\n")
o.append(
    f"""<style>
.ev-fact{{border-bottom:3px solid #0f172a;padding-bottom:1px}}
.ev-goal{{border-bottom:3px dashed #0f172a;padding-bottom:1px}}
.ev-est{{border-bottom:3px dotted #0f172a;padding-bottom:1px}}
</style>

<table>
<tr>
<td align="center"><h2>{fact(str(len(tools)))}</h2>listed projects</td>
<td align="center"><h2>{fact(str(n_cats))}</h2>categories</td>
<td align="center"><h2>{estimate(k(tot))}</h2>combined GitHub stars</td>
<td align="center"><h2>{estimate(k(forks))}</h2>combined forks</td>
<td align="center"><h2>{estimate(f"{active}/{len(dated)}")}</h2>pushed in the last 30 days</td>
<td align="center"><h2>{fact(str(len(langs)))}</h2>languages</td>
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

- Star counts, fork counts, licences and archived flags are {fact("FACT")} values from each project's public GitHub repository page on {AS}. The unauthenticated GitHub REST API was rate-limited on the machine that built this snapshot, so those pages were used instead of `GET /repos`.
- Last-push dates are {fact("FACT")} values from each repository's commits Atom feed on {AS}. Existence of every GitHub URL was checked with `git ls-remote`.
- Primary languages are {fact("FACT")} values from the shields.io GitHub linguist language badge on {AS}. Repositories with no detectable language are omitted from the language count.
- Combined stars ({estimate(k(tot))}) and combined forks ({estimate(k(forks))}) are {estimate("ESTIMATE")}s: the arithmetic sum of those per-repository FACT counts, with no weighting and no unique-user deduplication. A person who stars two projects is counted twice. The totals cover only repositories for which that field was counted ({len(starred)} of {len(tools)} entries for stars, {len(forked)} of {len(tools)} for forks).
- Pushed in the last 30 days ({estimate(f"{active}/{len(dated)}")}) is an {estimate("ESTIMATE")}: the number of listed entries whose FACT last-push date is on or after {ACTIVE_SINCE}. The denominator is the number of entries for which a date was counted.
- Language and category counts, and the licence badges, are {estimate("ESTIMATE")}s of FACT fields. Star badges next to each entry update live and may differ from this snapshot.
"""
)
top = sorted(starred, key=lambda t: -S[t[1]]["stars"])[:10]
mx = S[top[0][1]]["stars"]
o.append(
    '### 🏆 Leaderboard\n\nStar counts in this table are FACT values from the snapshot. The bars are only a visual scale.\n\n<table>\n<tr><th>Rank</th><th>Project</th><th>Kind</th><th align="right">Stars</th><th></th></tr>'
)
for i, t in enumerate(top, 1):
    s = S[t[1]]["stars"]
    bar = "█" * max(1, round(s / mx * 20))
    medal = ["🥇", "🥈", "🥉"][i - 1] if i < 4 else i
    o.append(
        f'<tr><td align="center">{medal}</td><td><b>{t[0]}</b></td><td>{kind[t[1]]}</td><td align="right">{fact(k(s))}</td><td><code>{bar}</code></td></tr>'
    )
o.append("</table>\n")
o.append("\n### Stars by category\n")
o.append(
    "These category totals are ESTIMATE sums of the per-repository FACT star counts.\n\n```mermaid\npie showData\n    title Combined GitHub stars by category"
)
for n in CATS:
    sub = [t for n2, _, ts in C if n2 == n for t in ts if S[t[1]]["stars"] is not None]
    o.append(f'    "{n}" : {sum(S[t[1]]["stars"] for t in sub)}')
o.append("```\n")
lc = {}
for t in tools:
    L = LICNAME.get(S[t[1]]["lic"], S[t[1]]["lic"])
    lc[L] = lc.get(L, 0) + 1
o.append(
    "### Licences\n\n"
    + " ".join(
        f"![{L}](https://img.shields.io/badge/{U.quote(str(L).replace('-', '--'))}-{c}-64748b?style=flat-square)"
        for L, c in sorted(lc.items(), key=lambda x: -x[1])
    )
    + "\n\nThese badge counts are ESTIMATE tallies of the SPDX identifier recorded for each repository. "
    + '"Custom" or "None" means GitHub could not match a standard SPDX licence. '
    + "Where a licence file in the tree could be read, the entry text names it. "
    + LICENCE_NOTE
    + "\n"
)

i = 0
while i < len(C):
    n, part, ts = C[i]
    o.append(f"## {n}\n")
    if n in INTRO:
        o.append(INTRO[n] + "\n")
    while True:
        for t in ts:
            desc = t[2]
            if not desc.endswith("."):
                desc += "."
            o.append(f"- [{t[0]}]({item_url(t[1])}) - {desc} {star_badge(t[1])}")
        o.append("")
        if i + 1 < len(C) and C[i + 1][0] == n:
            i += 1
            n, part, ts = C[i]
            continue
        break
    i += 1

o.append(related_section())
o.append(
    "## Star history\n\n"
    f"[![Star History Chart](https://api.star-history.com/chart?repos=EdisonTKPcom/{SLUG}&amp;type=Date)](https://www.star-history.com/#EdisonTKPcom/{SLUG}&Date)\n"
)
o.append(
    "## Contributing\n\nContributions welcome! Read the [contribution guidelines](contributing.md) first.\n\n"
    '<div align="center">\n\n'
    "If this list helped you find a tool, give it a ⭐ so others can find it.\n\n"
    "</div>\n"
)
(ROOT / "README.md").write_text("\n".join(o))
print(
    f"wrote README.md tools={len(tools)} stars={tot} "
    f"forks={forks} langs={len(langs)} active={active}/{len(dated)} cats={n_cats}"
)
print("no_stars", no_stars, "no_forks", no_forks, "no_push", no_push)
print("archived", [t[1] for t in archived])
for n in CATS:
    sub = [t for n2, _, ts in C if n2 == n for t in ts]
    sub_stars = sum(S[t[1]]["stars"] or 0 for t in sub)
    print(f"  {n}: {len(sub)}  stars={sub_stars}")
print("languages:", ", ".join(langs))
print("licences:", lc)
