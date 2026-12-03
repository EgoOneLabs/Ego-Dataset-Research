# Egocentric and Real-World Embodied AI Datasets: Research and Selection Report v0.5

[<kbd>← 简体中文</kbd>](具身智能真机数据集调研与数据资产选型报告.md) · **English**

> Scope: egocentric, first-person and wearable data; human-to-robot transfer; real-world robot datasets, benchmarks, capture systems and integration samples.
>
> Use the report to select datasets for VLA, world models, video foundation models, long-video memory, audio-visual MLLMs, 3D/4D reconstruction and in-house capture planning.
>
> Public sources last checked on 2026-12-03. Paper, data-card, file-list and loader checks document the available evidence. Sample loading, training and commercial permissions are tracked separately in section 18.
>
> The Chinese edition is the primary version. See section 1, Git history and the [contribution guide](../CONTRIBUTING.md).

---

# 1. Revision history

| Version | Date | Change type | Scope | Key changes | Sections affected | Evidence | Notes |
| --- | --- | --- | --- | --- | --- | --- | --- |
| v0.5 | 2026-12-03 | Collaborative edition and bilingual update | Original 20 sections and complete English edition | Verified viewpoints, size, access and terms, recalculated scores and added recent datasets and source links | Entire report | First-party sources and anonymous link checks | August 2026 to 2026-12-03; earlier papers with recent data releases are flagged |
| v0.4 | 2026-06-24 | Consolidation, stricter ego criteria, status review and Markdown cleanup | Full report, 19 added ego resources, follow-up checks on [OpenEgo][src-openego], [TASTE-Rob][src-taste-rob], [EgoScale][src-egoscale], [Gen-EgoData][src-gen-egodata] and X, and 2025–2026 public releases | Integrated new resources across the findings, taxonomy, tables, scores, capability matrices, access priorities, task mapping, compliance, open questions and sources. Marked [Ego-Exo4D][src-ego-exo4d], [Assembly101][src-assembly101] and [Charades-Ego][src-charades-ego] as mixed or paired ego/exo data, [EPIC Fields][src-epic-fields] as a geometry and pose derivative of [EPIC-KITCHENS][src-epic-kitchens-100], OpenEgo as an integration layer, and EgoScale as a method and training-corpus reference without an open full download. | Entire report | Official project pages and documentation, GitHub, Hugging Face, arXiv, OpenReview, paper pages and data hosts. Full gated data was not downloaded again. | Historical release note |
| v0.3 | 2026-05-20 | Framework and selection workflow | Full structure and key 2025–2026 ego datasets | Distinguished datasets, benchmarks, capture systems and engineering samples. Added counting conventions, verification levels, matrix symbols, weighted scores, compliance, comparisons for in-house capture, and maintenance. | Entire report | Public dataset cards, official project pages, papers, GitHub, Hugging Face and ModelScope | Gated schemas, actual download availability and license details merited follow-up |
| v0.2 | 2026-05-10 | Annual update and corrections | Recent 2025–2026 ego datasets | Added [Egocentric-100K][src-egocentric-100k], [EgoVerse][src-egoverse], [EgoLive][src-egolive], [OpenEgo][src-openego], [MicroAGI01][src-microagi01], [IndEgo][src-indego], [EgoBrain][src-egobrain], [Ego-1K][src-ego-1k], [EgoAVU][src-egoavu], [EgoSound][src-egosound], [EgoGazeVQA][src-egogazevqa], [EgoCross][src-egocross], [Ego-R1][src-ego-r1], [EgoNight][src-egonight], [EgoDynamic4D][src-egodynamic4d], [EgoFun3D][src-egofun3d], [PRISM-100K][src-prism-100k] and others | Resource table, capability matrix and scores | Public pages | Several projects were changing quickly |
| v0.1 | 2026-04-02 | Initial edition | Ego data development from 2018 to 2026 | Introduced dataset and organization comparisons, annotation and capability matrices, processing workflows, [AoE][src-aoe] and downstream scoring | Entire report | Public materials | Resource tiers, counting, licensing and verification had yet to be defined separately |

---

# 2. Key findings

## 2.1 Overall assessment

Classify samples by viewpoint first: head-mounted first person, mixed ego/exo, handheld or wrist-mounted hand-eye, or fixed external. Then record whether the resource is raw, derived, integrated, synthetic or an engineering sample. Record intended use, access, licensing and sample-read evidence separately. For robot control, check execution logs, control coordinate frames and action semantics as well.

| Type | Resources | Ingestion strategy | Checks before training |
| --- | --- | --- | --- |
| Primary raw or structured ego data | [Ego4D][src-ego4d], [EgoDex][src-egodex], [EPIC-KITCHENS-100][src-epic-kitchens-100], [HoloAssist][src-holoassist], [ADT][src-aria-digital-twin], [AEA][src-aria-everyday-activities], [HOI4D][src-hoi4d], [HOT3D][src-hot3d], [EGTEA Gaze+][src-egtea-gaze], [GTEA][src-gtea], [GTEA Gaze][src-gtea-gaze-gtea-gaze], [Reading in the Wild][src-reading-in-the-wild], [SAYCam][src-saycam], [Stereo-550][src-stereo-550-ego-oscar] | Catalog as head-mounted data. Treat SAYCam as controlled data involving children. | License, accessible file layout, de-identification, sample loader, modalities and split |
| Mixed or paired ego/exo | [Ego-Exo4D][src-ego-exo4d], [Assembly101][src-assembly101], [Charades-Ego][src-charades-ego], [Nymeria][src-nymeria], [EgoLife][src-egolife-egolifeqa], [IndEgo][src-indego] | Retain subject, camera and synchronization-group labels. Select an explicit subset for ego-only experiments. | Ego view in the relevant release, wearer/observer identity mapping and sample counts |
| Hand-eye and fixed-view comparisons | [DROID][src-droid], [Open X-Embodiment][src-open-x-embodiment], [UMI][src-universal-manipulation-interface-umi], [TASTE-Rob][src-taste-rob] | Use DROID/OXE to check robot action interfaces, UMI to check handheld capture and action mapping, and TASTE-Rob as a fixed-view hand–object video comparison. | Camera mount, action source, robot embodiment, and joint/end-effector reference frames |
| Synthetic data and engineering samples | [ASE][src-aria-synthetic-environments], [Gen-EgoData][src-gen-egodata] | Use for synthetic-domain experiments and [MCAP][src-mcap] pipeline checks, respectively. | Domain labels, available sample count and action field semantics |
| Derived geometry and data layer | [EPIC Fields][src-epic-fields] | Supplement [EPIC-KITCHENS-100][src-epic-kitchens-100] with poses, point clouds and 3D consistency. Count source video hours once. | Alignment with EPIC-KITCHENS video IDs, frames, poses and [COLMAP][src-colmap]/point-cloud versions |
| Integration, API or registry | [OpenEgo][src-openego], [EgoVerse][src-egoverse] registry and processing code | Use for data standardization and training access. Track the license of each underlying source. | Provider, episode hash, source license and redistribution limits |
| Method or training-corpus statement | [EgoScale][src-egoscale] | Use as a reference for VLA scaling and human-to-robot transfer. | Corpus availability, downloadability, commercial terms and robot-aligned content |
| Insufficient evidence or placeholder | X | Exclude pending identification. | Official name, source, capture device, sample path, paper or dataset card |

## 2.2 Priority resources by goal

| Goal | Resources to review first | Why | Onboarding guidance |
| --- | --- | --- | --- |
| Embodied world models and 4D multimodal experience | [Xperience-10M][src-xperience-10m], [EgoLive][src-egolive], [Ego-Exo4D][src-ego-exo4d], [Nymeria][src-nymeria], [ADT][src-aria-digital-twin], [HOT3D][src-hot3d], [HOI4D][src-hoi4d], [EgoDynamic4D][src-egodynamic4d], [Ego-1K][src-ego-1k] | Video, geometry, trajectories, depth, hand/body signals and temporal state changes | Separate Ego-Exo4D total video hours from ego-only hours. Use Nymeria, ADT, HOT3D and HOI4D to supplement geometry and hand–object supervision. |
| VLA and robot imitation learning | [EgoDex][src-egodex], [OpenEgo][src-openego], [EgoVerse][src-egoverse], [EgoLive][src-egolive], [HOT3D][src-hot3d], [HOI4D][src-hoi4d], [MicroAGI01][src-microagi01], [Gen-EgoData][src-gen-egodata] | Hand trajectories, action primitives, task language, objects and transferable actions | Start with EgoDex for tabletop dexterity. OpenEgo standardizes hand poses and action primitives. Use fixed-camera [TASTE-Rob][src-taste-rob] as auxiliary video supervision and Gen-EgoData for MCAP and schema checks. |
| Video foundation-model pretraining | [Egocentric-100K][src-egocentric-100k], [Egocentric-10K][src-egocentric-10k], [Ego4D][src-ego4d], [EPIC-KITCHENS-100][src-epic-kitchens-100], [HoloAssist][src-holoassist], [Charades-Ego][src-charades-ego] first-person subset | Large RGB collections, scene diversity and reliable clips | Egocentric-100K and 10K provide scale with a narrow set of modalities. Ego4D, EPIC-KITCHENS and Charades-Ego support benchmarking, supervised fine-tuning and sanity checks. |
| Audiovisual MLLMs and sound reasoning | [EgoAVU][src-egoavu], [EgoSound][src-egosound], [Ego4D][src-ego4d], [HoloAssist][src-holoassist], [HD-EPIC][src-hd-epic] | Audio, video and QA or instruction data | EgoAVU and EgoSound inherit source restrictions. HoloAssist adds dialogue and collaborative tasks for interactive assistants. |
| Gaze, attention and intent | [EGTEA Gaze+][src-egtea-gaze], [GTEA Gaze][src-gtea-gaze-gtea-gaze], [Reading in the Wild][src-reading-in-the-wild], [AEA][src-aria-everyday-activities], [Ego-Exo4D][src-ego-exo4d], [IndEgo][src-indego], [EgoGazeVQA][src-egogazevqa] | Gaze, eye tracking, head pose or a proxy for attention | Reading in the Wild is a useful source for gaze, text interaction and contextual AI as well as reading. |
| Long-video memory and wearable assistants | [EgoLife][src-egolife-egolifeqa], [TeleEgo][src-teleego], [Ego-R1][src-ego-r1], [EgoTL][src-egotl], [Ego4D][src-ego4d], [SAYCam][src-saycam], [BabyView][src-babyview] (watch list) | Long context, event memory, personal perspectives and retrieval reasoning | SAYCam and BabyView involve children and homes. Establish ethics and use authorization before considering them for research training. |
| Low-cost or in-house real-world capture | [AoE][src-aoe], [EgoKit][src-egokit], [Quest 3][src-quest-3], Apple Vision Pro, [PICO][src-pico] and direct phone capture, [Aria Gen 2 Pilot Dataset][src-aria-gen-2-pilot-dataset] | Controlled capture, common schemas, scalable cost and privacy from capture onward | Track the Aria Gen 2 pilot for the next generation of glasses sensors and on-device perception outputs. |

## 2.3 Main risks

| Risk | Why it matters | Mitigation |
| --- | --- | --- |
| Mismatched size definitions | Paper totals, host storage, sample subsets and commercial products often differ. | Report declared and currently accessible scale separately. Record the verification date. |
| Restrictions on commercial use | Ego data can capture people, homes, workplaces, voices and physiological signals. Many releases are gated or non-commercial. | Maintain an asset-level compliance record and obtain the appropriate legal or data-governance review before training. |
| Raw versus estimated signals | Hands, depth, SLAM and object state can be model estimates. | Record the provenance in the capability matrix using R/H/A/E/S/P/G/I. |
| Schema untested on downloaded files | Full fields or folder layouts can be hidden behind an access gate. | Mark L2/L3 as appropriate and start with a sample or the smallest split. |
| Difficulty mapping human video to robot actions | Many ego datasets provide video and text without executable actions. | Test hand–object representations with human ego data and real robot actions with [DROID][src-droid]/[OXE][src-open-x-embodiment]. Use [UMI][src-universal-manipulation-interface-umi] to compare mappings from handheld demonstrations to robot control. |
| Mixed viewpoints | [Ego-Exo4D][src-ego-exo4d], [Assembly101][src-assembly101] and [Charades-Ego][src-charades-ego] include viewpoints beyond first person. | Store `view_type`, `camera_mount`, `source_dataset` and `is_ego_only`. |
| Privacy and sensitive information | Faces, voices, homes and workplaces, eye motion, EEG/EMG and daily trajectories can be sensitive. | Use de-identification, access and use controls, and model-output risk assessment. |

**Recent updates (August 2026 to 2026-12-03).** Compare [HubEgo-100K][src-hubego-100k], [Wake Egocentric 100h][src-wake-egocentric-100h] and [RekaDaily-10k][src-rekadaily-10k] for RGB and IMU. For hand-object and motion supervision, compare [Gen-HumanEgo][src-gen-humanego], [TouchScale][src-touchscale], [RoboMoCap][src-robomocap] and [Awaken-Human][src-awaken-human]. See [NextMe-800][src-nextme-800-nextact] for long-term memory and [EgoDepth-Bench][src-egodepth-bench] for metric depth. Keep release targets, paper totals and accessible shards separate. Section 6.2 tracks the availability of [ZEGO][src-zego] and [EgoCARBS][src-egocarbs].

---

# 3. Viewpoint criteria, counting rules and verification levels

## 3.1 Strict ego criteria

| Classification | Meaning | Asset or training handling |
| --- | --- | --- |
| ✅ Head-mounted ego | The camera is mounted on the head or on a head-worn device and moves with the primary subject. | Record as human head-mounted first-person footage. |
| ⚠️ Includes ego views | Also contains third-person, fixed external or paired ego/exo views. | Select an ego subset or explicitly record `view_type` in metadata. |
| 🧩 Ego-derived or integrated layer | Adds poses, point clouds, an API, a common format or secondary annotations to existing recordings. | Count underlying content once and track source terms. |
| Hand-eye or fixed mount | A handheld, wrist or end-effector camera moves with the person’s hand or the robot. A fixed external camera gets its own label. | Record the mount, observation subject and action source for comparison. |
| ❓ Insufficient evidence | A name, URL, sample or capture description is missing. | Hold out until corroborated. |

## 3.2 Source priority for counting

A resource can have several figures for paper scale, official card scale, Hugging Face file size, sample size and commercial or production scale. Use the following evidence order.

1. Current figures from the official project, documentation or host.
2. Formal figures in a paper, arXiv preprint or conference publication.
3. Values in an official GitHub README, download script or schema.
4. Accessible volume displayed by Hugging Face, ModelScope or a data mirror.
5. Promotional figures from press releases, blogs or secondary articles.

Record paper claims, release manifests and accessible samples separately for each asset and version. Specify whether duration means elapsed scene time, a single view, summed camera streams or collection person-hours. For file size, indicate manifest, package or full release. [HoloAssist][src-holoassist]'s 166 h and 169 h come from different sources. [Ego-Exo4D][src-ego-exo4d] total video hours and ego-only hours count different media.

## 3.3 Verification levels

| Level | Evidence | Decision supported |
| --- | --- | --- |
| L0 | News or secondary coverage only, or no identifiable official source | Watch list only |
| L1 | Official project page or paper located | Assess research relevance |
| L2 | Host or download entry located | Initial selection |
| L3 | Official file layout, schema, loader or accessible sample manifest inspected | Estimate integration effort |
| L4 | Sample downloaded and successfully read | Small experiment |
| L5 | Major splits or the full dataset downloaded and the loader tested | Formal training or evaluation |
| L6 | Used in internal training, evaluation or product validation | Established asset |

This review draws on public sources. Key rows report L1–L3, with follow-up on remaining items in §18. L4–L6 require reproducible sample scope and version, plus read logs or experiment records. Licensing and sensitive-data authorization are independent of these levels.

## 3.4 Capability matrix symbols

| Symbol | Meaning | Interpretation |
| --- | --- | --- |
| R | Raw | Original sensor data, such as video, audio, IMU or device intrinsics |
| H | Human | Manually labeled or verified |
| A | Automatic | Generated by a model or processing pipeline |
| E | Estimated | Inferred signal, such as monocular depth, SLAM or [HaMeR][src-hamer-mano-wilor]/[MANO][src-mano] hand pose |
| S | Synthetic | Generated or simulated data |
| P | Paper-only | Mentioned in the paper and unconfirmed in a public schema or card |
| G | Gated | Specific fields need confirmation after access is granted |
| I | Inherited | Modality, license or restriction inherited from a source dataset |
| △ | Varies or unverified | Depends on view, subset or version, or public evidence is insufficient |
| — | Availability unconfirmed | No public evidence of support or distribution |

---

# 4. Development of ego and real-world robot data, 2018–2026

| Phase | Period | Representative resources | Main objectives | Key change |
| --- | --- | --- | --- | --- |
| 1. General first-person video understanding | 2018–2021 | [EPIC-KITCHENS][src-epic-kitchens-100], [Charades-Ego][src-charades-ego], [Ego4D][src-ego4d], [GTEA][src-gtea]/[EGTEA][src-egtea-gaze] | Action recognition, activity understanding, short-video captions and episodic memory | Small kitchen and home datasets grew into global first-person benchmarks. |
| 2. Structured multiview and multimodal data | 2022–2024 | [Ego-Exo4D][src-ego-exo4d], [HOI4D][src-hoi4d], [HOT3D][src-hot3d], [HoloAssist][src-holoassist], [Assembly101][src-assembly101], [EPIC Fields][src-epic-fields] | Ego/exo alignment, 3D pose, point clouds, gaze, procedures and object interaction | Added global spatial context and geometric supervision alongside first-person video. |
| 3. First person to embodied supervision | 2024–2026 | [EgoMimic][src-egomimic], [EgoVLA][src-egovla], [EgoDex][src-egodex], [OpenEgo][src-openego], [EgoVerse][src-egoverse], [EgoLive][src-egolive], [UMI][src-universal-manipulation-interface-umi] | Convert human first-person observations into robot-learnable actions, trajectories, hand poses and language-aligned action primitives | Video understanding expanded into manipulation learning. |
| 4. Scaled capture and world models | 2025–2026 | [Egocentric-10K][src-egocentric-10k]/100K, [Xperience-10M][src-xperience-10m], [EgoSuite-Open100K][src-egosuite-open100k], [Stereo-550][src-stereo-550-ego-oscar], [AoE][src-aoe], [IndEgo][src-indego], [A2PD][src-aria-gen-2-pilot-dataset] | Low-cost collection at scale, 4D experience, SLAM, depth, IMU and hands | Collection expanded from one-off benchmarks into ongoing data production and sourcing. |
| 5. Specialized MLLM and VLM benchmarks | 2025–2026 | [EgoAVU][src-egoavu], [EgoSound][src-egosound], [EgoGazeVQA][src-egogazevqa], [EgoCross][src-egocross], [Ego-R1][src-ego-r1], [EgoThinker][src-egothinker], [EgoNight][src-egonight], [EgoBrain][src-egobrain], [EgoEMG][src-egoemg], [HD-EPIC][src-hd-epic], [Reading in the Wild][src-reading-in-the-wild] | Audio, gaze, low light, long video, chain-of-thought/chain-of-tool-thought, EEG/EMG and multiview 3D synthesis | General datasets were supplemented by focused evaluations and supervision. |
| 6. New smart glasses and contextual AI | From 2026 | [Aria Gen 2 Pilot Dataset][src-aria-gen-2-pilot-dataset], [Aria Research Kit][src-aria-research-kit], [EgoKit][src-egokit], direct [Quest 3][src-quest-3]/Apple Vision Pro/[PICO][src-pico] capture | Raw sensors, on-device perception, post-processed MPS and synchronized multi-person capture | Capture design now combines device sensors, on-device perception and offline processing. |

[DROID][src-droid] and [Open X-Embodiment][src-open-x-embodiment] represent a parallel real-robot track. These resources count robots, trajectories and camera viewpoints, and support comparisons of action representations and closed-loop control.

By December 2026, large corpora were often being released in batches. [HubEgo-100K][src-hubego-100k], [TouchScale][src-touchscale] and [Awaken-Human][src-awaken-human] report distinct figures for paper corpora, release targets and currently hosted data.

---

# 5. Resource tiers

| Tier | Definition | Representative resources | Selection question |
| --- | --- | --- | --- |
| A. Raw or controlled datasets | Defined host, scale, license, schema or download entry for raw or near-raw multimodal data | [Ego4D][src-ego4d], [Ego-Exo4D][src-ego-exo4d], [Egocentric-10K][src-egocentric-10k]/100K, [Xperience-10M][src-xperience-10m], [EgoDex][src-egodex], [EgoLive][src-egolive], [EgoVerse][src-egoverse], [MicroAGI01][src-microagi01], [IndEgo][src-indego], [Nymeria][src-nymeria], [HoloAssist][src-holoassist], [ADT][src-aria-digital-twin], [AEA][src-aria-everyday-activities], [HOI4D][src-hoi4d], [HOT3D][src-hot3d], [Assembly101][src-assembly101], [SAYCam][src-saycam], [Stereo-550][src-stereo-550-ego-oscar], [EgoSuite-Open100K][src-egosuite-open100k] | Is it downloadable and suitable for training or commercial use? Are the modalities sufficient? |
| B. Benchmarks and annotation extensions | QA, VQA, reasoning, instruction or secondary labels, often linked to upstream media | [EgoAVU][src-egoavu], [EgoSound][src-egosound], [EgoGazeVQA][src-egogazevqa], [EgoCross][src-egocross], [Ego-R1][src-ego-r1], [EgoThinker][src-egothinker], [EgoNight][src-egonight], [EgoDynamic4D][src-egodynamic4d], [EPIC Fields][src-epic-fields], [EGTEA][src-egtea-gaze]/[GTEA][src-gtea]/[GTEA Gaze][src-gtea-gaze-gtea-gaze], [Reading in the Wild][src-reading-in-the-wild] | Is it useful for training, evaluation or diagnosis? Does it require upstream access? |
| C. Capture systems and processing pipelines | Capture methods, annotation pipelines or production capability | [AoE][src-aoe], [EgoKit][src-egokit], direct [Quest 3][src-quest-3]/XR capture, [EgoLive][src-egolive]/JoyEgoCam pipeline, [Aria Gen 2 Pilot Dataset][src-aria-gen-2-pilot-dataset], [EgoScale][src-egoscale], [OpenEgo][src-openego], [OXE][src-open-x-embodiment] | Can we reproduce it, at what cost and throughput, and with what quality? |
| D. Engineering samples and small format references | Smaller resources with usable schemas for loader, viewer or training-interface checks | [Xperience-10M Sample][src-xperience-10m-sample], [Gen-EgoData][src-gen-egodata], [MicroAGI01][src-microagi01] sample, [EgoDex][src-egodex] test split, Voxel51 Egocentric\_10K\_subset | Can it serve as a data-pipeline example? |
| E. Commercial and production data | Data services that are private or require commercial arrangements and may offer greater coverage or quality | Xperience production data, [EgoVerse][src-egoverse] data partnerships, [EgoLive][src-egolive] marketplace, industrial capture services | Should we procure it, what is licensed, and can it be used for product training? |

Tier describes the resource's role. Capture viewpoint and domain are separate fields for head-mounted, mixed, hand-eye, fixed and synthetic data. See §6.2 for real-robot action comparisons.

---

# 6. Dataset selection tables

## 6.1 Tier A: Raw, controlled-access and training candidates

| Resource | Year | Organization | Ego viewpoint | Structure or format | Declared scale or current count | Key modalities | Access and license | Value | First integration step | Verification notes |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| [Xperience-10M][src-xperience-10m] | 2026 | Ropedia | ✅ Ego, multimodal experience | Episodes and HDF5 with six video streams, annotations, calibration, SLAM, depth, mocap and IMU | 10M interactions, 10,000 h, about 31.9 TB in the Hugging Face file listing and about 1 PB declared overall | Six RGB streams, audio, stereo depth, camera pose/SLAM, hand and full-body mocap, IMU and language | Human review. Public applications are limited to approved non-commercial uses. | Joint modeling of vision, geometry, movement and language | Check access to the project sample, then inspect the viewer and terms. | L3. Track the declared corpus, hosted manifest and approved files separately. |
| [Egocentric-100K][src-egocentric-100k] | 2025 | Build AI | ✅ Ego | [WebDataset][src-webdataset] factory/worker TAR shards with MP4 and JSON metadata | Card: 100,405 h, 2,010,759 clips, 456×256 at 30 fps, 24.79 TB, no audio | Head-mounted RGB, intrinsics and metadata | Apache-2.0. Files require access approval. | Very large industrial first-person video collection | Request Hugging Face access and test streaming on a small shard. | L3. Card storage and total host storage can differ. Report 10K and 100K separately without deduplication evidence. |
| [Egocentric-10K][src-egocentric-10k] | 2025 | Build AI | ✅ Ego | WebDataset, MP4 and JSON metadata with worker-level camera intrinsics | Card: 10,000 h, 192,900 clips, 1080p at 30 fps, 16.4 TB, no audio | Head-mounted RGB, intrinsics and metadata | Apache-2.0. Files require access approval. | High-resolution industrial first-person baseline | Test decode throughput on a public subset or one factory. | L3. Pin each release when comparing resolution or throughput. |
| [EgoSuite-Open100K][src-egosuite-open100k] | 2026 | Lightwheel | ✅ Head-mounted and head-plus-wrist variants | Gated Hugging Face Buckets. Annotated samples in [LeRobot][src-lerobot-mcap-webdataset-zarr] v3 or [MCAP][src-mcap], raw samples in MP4 plus JSON, with manifest. | 100,000 h planned: 90,000 h EgoStandard and 10,000 h EgoPro. August 2026 first release announced at 10,000 h. EgoDemo is a 50 h sample. | Head-mounted RGB, EgoPro wrist views, with 3D hand/full-body poses and event semantics on some subsets | Hugging Face application. Card specifies `commercial-training-no-resale-v1.0`. | Pretraining on human manipulation at scale and comparing head-mounted and wrist views | After getting EgoDemo, select one annotation format and a few episodes. Check the manifest, `source_episode_uuid` and pose coordinates. | The first release figure comes from the announcement. Use subset manifests for current access counts. LeRobot and MCAP package the same annotated samples. [Announcement](https://huggingface.co/blog/LightwheelAI/egosuite-open100k) · [EgoDemo card](https://huggingface.co/datasets/LightwheelAI/EgoDemo) |
| [EgoVerse][src-egoverse] | 2026 | Georgia Tech, Stanford, UCSD, ETH, Meta, Scale AI and others | ✅ Ego, living dataset | Browser, processing and training code, [Zarr][src-zarr] and episode registry | Paper snapshot: 1,362 h, 79,692 episodes, 1,965 tasks, 240 scenes and 2,087 demonstrators | Egocentric demonstrations, pose/head tracking, dense language and task metadata | Project and source terms. Code is MIT-licensed. | Platform for transferring human demonstrations to robots | Pin the release and run the GitHub loader. | L3. Refer to the current browser and upstream releases. Keep Scale's pre- and post-reprocessing hashes distinct and check terms by source. |
| [EgoLive][src-egolive] | 2026 | JoyEgoCam / EgoLive team | ✅ Stereo ego for real-world tasks | Custom head-mounted stereo rig with an automated annotation pipeline | 1,680 h, 65,866 episodes and 346 real-world tasks. Stereo at 2160×2160 and 60 fps. | Stereo RGB, IMU, 6D wrist and hand trajectories, segmentation, depth, localization and language | Paper points to JD Cloud's data marketplace. Data terms and full access remain unverified. | Real tasks with stereo video and dense automated annotation | Confirm marketplace permissions and sample schema. | L2. Paper specifies synchronized 200 Hz IMU. Marketplace entry located; individual samples and full access remain unverified. |
| [Stereo-550 / Ego-OSCAR][src-stereo-550-ego-oscar] | 2026 | FPV Labs | ✅ Calibrated head-mounted stereo | Left/right MP4, per-session `calibration.json` and action-segment JSON. Synchronized IMU CSV for some sessions. | About 550 h per camera or 1,100 camera-hours across both. 1,462 stereo sessions, 209,315 action segments and IMU for 1,271 sessions. | 1280×720 stereo RGB at 30 fps, intrinsics, stereo extrinsics, about 180 Hz six-axis IMU where available and action text. The paper also describes estimated hand poses. | Gated Hugging Face access. Card states CC BY 4.0, with no commercial rights for the hand-pose or tracking layer generated by [WiLoR][src-wilor]/[MANO][src-mano]. | Stereo/IMU synchronization, geometry checks and temporal hand–object supervision for comparison with head-mounted capture designs | Request access, select several IMU-equipped sessions, and check frame synchronization, IMU clocks, distortion and action intervals. | Track camera-hours and elapsed recording hours separately. Hand poses are estimated; check terms by field. [Card](https://huggingface.co/datasets/fpvlabs/stereo-550) · [Terms](https://www.fpvlabs.ai/license) · [Paper](https://arxiv.org/abs/2608.08285) |
| [EgoDex][src-egodex] | 2025 | Apple | ✅ Head-mounted, dexterous tabletop manipulation | MP4 and HDF5, with camera intrinsics, head/upper-body/hand and finger SE(3), and confidence | 829 h, about 338,000 episodes, 90M frames, 194 tabletop tasks, 1080p/30 Hz and about 2.0 TB in the paper. 725 h train, 7 h test and 97 h supplemental. | RGB, [ARKit][src-arkit] tracking and language | Public ZIPs. CC BY-NC-ND for data, separate code terms. | Detailed finger, wrist and tabletop manipulation representations | Check MP4/HDF5 pairing in the official test package and keep the test split separate. | L3. ARKit poses are device estimates, world coordinates are episode-specific, and text is generated. See [Apple's access guide](https://github.com/apple-aiml-research/ml-egodex#dataset-access-and-download). |
| [Ego4D][src-ego4d] | From 2021 | Meta and international consortium | ✅ Head-mounted, with extra signals for some tasks | Official downloads, video, annotations and task packages | Homepage: 3,670 h and 923 participants. Current docs: 3,600+ h and 926 participants. Both report 74 locations in nine countries. | First-person RGB. Audio, gaze, 3D and other modalities vary by task package. | Controlled data agreement. Current documentation points to Lab22. | General actions, anticipation, episodic memory and skill understanding | Follow the [official docs](https://ego4d-data.org/docs/) to the application and confirm the target release and benchmark. | L3. Identify the two sources for the counts. Record Goal-Step annotation versions separately from video versions. |
| [Ego-Exo4D][src-ego-exo4d] | 2023/2024 V2 | Meta and partner consortium | ⚠️ Mixed ego/exo | Synchronized views, takes, keysteps and procedure annotations, with CLI | V2: 1,286.30 video hours across views, 221.26 ego hours and 5,035 takes | Ego/exo video, multichannel audio, gaze, 3D point clouds, camera poses, IMU and language | Controlled data agreement via Lab22, with redistribution restrictions | Cross-view alignment, 3D, skill understanding and transfer | After approval, get metadata and annotations. Use `--views ego` for resources supporting the filter. | L3. V2 total hours include other views. Verify viewpoint and take against the manifest. |
| [EPIC-KITCHENS-100][src-epic-kitchens-100] | 2020/2022 | University of Bristol and others | ✅ First-person kitchen video | RGB video, action segments and narrations. Standard recognition, detection and anticipation benchmarks. | 100 h, 20M frames, about 90K actions, 700 videos and 45 kitchens | Kitchen RGB, narrations, verb/noun/action labels and masks | Project page states CC BY-NC 4.0. Review videos and annotations by asset. | Established first-person action benchmark and historical comparison | Get video or Extended Sequences first, then annotations, masks and frames. | A useful action and anticipation benchmark focused on kitchens. |
| [Nymeria][src-nymeria] | 2024 | Meta / Project Aria | ⚠️ Wearer ego and observer exo | Data manifest and official downloader with sequence filtering | 300+ h of activity, 1,200 sequences, 264 participants, 20 scenarios and 50 locations | Multi-device video, full-body mocap, IMU, gaze, trajectories and motion-language descriptions | Card states CC BY-NC 4.0, with Project Aria download steps | Kinematics, language alignment and daily-activity modeling | Start with one sequence and inspect wearer, observer, wrist and mocap streams. | L3. The [card](https://huggingface.co/datasets/projectaria/Nymeria) lists an observer device in each sequence. Count streams separately. |
| [HoloAssist][src-holoassist] | 2023 | Microsoft / HoloAssist team | ✅ Head-mounted mixed-reality interaction | Official modality packages for compressed video, labels and sensors | Project page: 169 h. Paper: 166 h. 350 instructor–performer pairs and 20 tasks. | RGB, pitch-altered audio, actions, dialogue, depth, gaze, head and hand tracking, and IMU | CDLA-Permissive-2.0; individual bundles are described on the download page. | Collaborative instructions, error detection, intervention and hand prediction | Start with labels and a few sessions, and check synchronization and accompanying fields. | L3. Preserve both duration figures and their sources. Full compressed video bundle: 144.62 GB. Labels: about 111 MB. |
| [Aria Digital Twin][src-aria-digital-twin] / ADT | 2023–2024 | Project Aria | ✅ Ego with strong 3D ground truth | `aria_dataset_downloader` filtered by sequence or data type. Separate object models. | 236 sequences, about 3.5 TB excluding MPS | Aria VRS, RGB/SLAM, object, environment and device ground truth, MPS output and 3D assets | Project Aria terms and Explorer download | 3D ground truth, scene understanding, tracking and segmentation | Run an official sample sequence before filtering by `data_types`. | Current download documentation lists 236 sequences. Prefer that count when planning downloads. |
| [Aria Everyday Activities][src-aria-everyday-activities] / AEA | 2024 | Project Aria | ✅ Multimodal daily-activity ego | `aria_dataset_downloader`, main VRS, annotations and MPS output | 143 recordings/sequences, about 353 GB, five sites and more than 7.5 accumulated hours | Multimodal egocentric signals, 3D trajectories, scene point clouds, 3D gaze and speech transcription | Project Aria and Hugging Face terms | Everyday activity, multi-user synchronization and wearable contextual AI | Download one sequence to check Project Aria Tools. | A moderate-scale daily-activity set with less action supervision than dedicated manipulation data. |
| [Aria Synthetic Environments][src-aria-synthetic-environments] / ASE | 2023–2024 | Project Aria | ✅ Synthetic ego | Procedural scenes and ASE downloader with scene-ID filters | 100K procedural indoor scenes, roughly 23 TB for the full download | Simulated Aria RGB, segmentation, depth, pose and related signals | Project Aria synthetic-data terms | 3D consistency, scene understanding and synthetic pretraining | Start with scene IDs 0–9. Mark the synthetic domain in training. | Account for domain shift when combining synthetic and real ego recordings. |
| [HOI4D][src-hoi4d] | 2022 | HOI4D team | ✅ Ego RGB-D hand–object interaction | OneDrive and Baidu Netdisk. RGB, depth, CAD models, annotations, camera parameters and hand pose. | 2.4M ego RGB-D frames, 4,000 sequences, 9 participants, 800 object instances, 16 categories and 610 rooms | RGB-D, 3D hand pose, object pose, segmentation, CAD meshes and scene point clouds | Project page states CC BY-NC 4.0. Check terms by asset class. | Category-level hand–object interactions, RGB-D and 4D perception | Start with annotations and camera parameters, then add RGB, depth, hand poses and CAD. | L3. Project and formal paper report nine participants. An earlier arXiv abstract states four. |
| [HOT3D][src-hot3d] | 2024–2026 | Project Aria / Meta | ✅ Ego with detailed hand–object 3D | Email application and download JSON, HOT3D toolkit, VRS or WebDataset clips | More than 800 minutes, about 833 minutes, 19 subjects, 33 objects and more than 1M multiview frames. Paper reports 3.7M+ images. | Aria/[Quest 3][src-quest-3] ego video, 3D hand/object pose, gaze, 2D boxes, SLAM point clouds and 3D object models | Application, Project Aria and Hugging Face terms | Fine 3D tracking, VLA hand–object supervision, BOP and hand tracking | Start with assets and one sequence. Download JSON URLs can expire. | Short duration compared with large video corpora, with dense 3D supervision. |
| [Assembly101][src-assembly101] | 2022 | Meta, NUS and others | ⚠️ Eight fixed and four head-mounted cameras | Official multiview Hugging Face data with separate annotation and download guides | 4,321 multiview recordings across 101 toys, 100K+ coarse and 1M fine action segments and 18M 3D hand poses | Synchronized RGB, action segments and 3D hands | Moved to Hugging Face in May 2026. CC BY-NC 4.0. | Assembly procedures, error correction and cross-view comparisons | Select egocentric views from the Hugging Face manifest, verify camera IDs and retain take IDs. | L3. The former Google Drive download script is historical. |
| [Charades-Ego][src-charades-ego] | 2018 | Ai2, CMU, INRIA and others | ⚠️ Paired first/third person | Ai2 annotation ZIP, 480p and original video TARs | 7,860 videos and 68,536 temporal annotations; 480p archive about 11.38 GB | RGB, temporally localized activities and text | Archive links respond; current data terms await confirmation | Cross-view recognition and temporal localization | Start with official annotations. Confirm terms before selecting the matching first-person videos. | L2. Old project and license URLs redirect; links to the official archives were verified. |
| [SAYCam][src-saycam] | 2017/2021 | Databrary / SAYCam team | ✅ Child-worn head camera | Databrary authorization and AVI head-camera videos | About 2 h per week of longitudinal recording, under restricted access | Child-perspective video, some naturalistic speech/transcripts, everyday and home settings | Databrary access and ethics requirements | Child development, longitudinal visual experience and developmental pretraining research | Obtain Databrary authorization before a small web download. | High privacy sensitivity. Use only for specifically approved research. |
| [MicroAGI01][src-microagi01] | 2026 | MicroAGI Labs | ✅ Head-mounted household manipulation | Cut and uncut MCAP plus video previews | The same ModelScope page lists 701 recordings / 84 task types in the summary and 618 MCAP / 116 task types in Quick Facts. Version reconciliation is pending. | RGB-D, six-degree-of-freedom camera pose, hand keypoints and task text | Use the publisher's ModelScope listing to verify access. Card references `maginoresell`. | Format reference for household RGB-D and MCAP | Check the current manifest and start with an allowed preview or one MCAP. | L3 for the public schema. Original Hugging Face access remains unconfirmed. Verify motion against actual topics. |
| [IndEgo][src-indego] | 2025 | Fraunhofer IPK, TU Berlin and others | ⚠️ Mixed industrial ego/exo | Project Aria multimodal data and processed outputs. Host still shows a reorganization notice. | 3,460 ego recordings, about 197 h, and 1,092 exo recordings, about 97 h. Use the storage count for the pinned Hugging Face revision. | Ego/exo video, gaze, narration, sound, motion, hand pose and SLAM point clouds | Card states CC BY 4.0 | Industrial collaboration, procedures, error detection and industrial Video QA | Pin the host revision, inspect one sample and record views individually. | L3. The host reports file reorganization and its viewer errors. Sample readability remains unverified. |
| [HubEgo-100K][src-hubego-100k] | 2026-11-16 paper; release 3 in December 2026 | Hub Labs | Head-mounted monocular phone | LeRobot v3 / MCAP | Paper v1: 10,124 h. Releases 1–3: 30,120 h, 216,372 episodes, 24,333 contributors. 100,000 h is the target. | 1080p/30 RGB, aligned IMU and task metadata | Card lists CC BY 4.0; files require an access request. | Large-scale human demonstrations from everyday workplaces | Sample release 3 shards and compare native and aligned IMU streams. | L3. Keep the first paper release, the three cumulative releases and the target separate. |
| [Wake Egocentric 100h][src-wake-egocentric-100h] | Release in November 2026; updated December 2026 | Wake | Head-mounted phone | LeRobot v3, MP4 and Parquet | Current export: 100.30 h, 926 episodes, 160 tasks and 448 contributors. | 30 fps RGB, aligned IMU and task text | Card states Apache-2.0 and public download; the HF API reports automatic gating. | Video/IMU ingest, decoding and timestamp checks | Read metadata/Parquet before fetching a video shard. | L3. Robot action/state are placeholders in the current 100h export. Check the 10h sample's hand fields separately. |
| [RoboMoCap][src-robomocap] | 2026-11-07 | BitRobot Foundation and collaborators | Head, wrist and external motion capture | Video, synchronized motion capture and calibration | 200+ h, 14 participants and 290+ activities. | Six head cameras, two wrist cameras, external video and 120 Hz optical full-body motion | Hosted card lists CC BY 4.0; the file listing is accessible. | Grounded human motion supervision across views | Choose a small participant subset and check view IDs, motion timestamps and calibration. | L3. Track head, wrist and external streams independently. |
| [RekaDaily-10k][src-rekadaily-10k] | 2026-08-06 announcement; public release update in September 2026 | Reka AI | Head-mounted and handheld phones; filter by viewpoint | Raw recordings and derived processed clips linked by video ID | Raw: 10,865 h / 412,050 videos. Processed: 10,200 h / 6,373,064 clips. | Household RGB, IMU for part of raw data, and derived automatic captions/QA | Both public data cards list Apache-2.0. | Household video pretraining and weak semantic supervision | Identify the head-mounted subset, then split by source video ID. | L3. Do not sum raw and processed durations. The announcement reports IMU for about 3,000 raw hours. |
| [Gen-HumanEgo][src-gen-humanego] | 2026-09-23 | GenRobot | Head-mounted multicamera rig | MCAP with six synchronized views and hierarchical annotations | Card: 1,847.7 h, 44,632 episodes and 10,257 tasks. | RGB, estimated 3D hands and depth, and task/subtask labels | Card lists CC BY-SA 4.0; files require the HF access form. | Multiview hand-object representations and ingest benchmarking | With access, inspect one MCAP for cameras, fields and provenance. | L3. Track estimated hands and depth separately, and retain a separate record for the 500-sample [Gen-EgoData][src-gen-egodata] release. |
| [TouchScale][src-touchscale] | 2026-10-07 | TouchScale / 2077AI | Head-mounted RGB-D plus bilateral wrist RGB | Synchronized video, tactile data, object meshes and instructions | Paper: 500 h. Current host: 100 h, 15,324 episodes, 929 tasks and 193 object meshes. | Head RGB-D, wrist RGB, 880 tactile taxels per hand and instructions | Hosted data are gated under CC BY-NC 4.0; contact publisher for commercial use. | Video/touch alignment and contact-rich manipulation supervision | Select an episode through the preview and inspect timestamps and missing tactile data. | L3. The verified hosted release is 100 h. |
| [Awaken-Human][src-awaken-human] | 2026-11-19 | EngineAI | [PICO][src-pico] headset; the current 200h release contains left-eye video | TAR.ZST video, action and body labels, with manifests and hashes | Paper corpus: about 50,000 h. 200h manifest: 12,698 recordings and 198.482 h. Separate 800h application. | Head RGB, body/hand/camera trajectories and action labels | The 200h tier is directly downloadable for noncommercial academic research with redistribution restricted. The 800h tier requires manual approval. | Transferable whole-body activity and manipulation representations | Start with the 200h index and manifest to check the needed actions and modalities. | L3. Track the paper's stereo acquisition separately from the actual 200h files. |
| [Open-AoE][src-open-aoe] | July 2026 paper; uploads completed on 2026-10-17 | inclusionAI / Ant Research | Body-worn first-person phone footage; filter using capture metadata | MP4, JSON, optional pose and reconstruction files | About 2,000 h uploaded, with separate 3 h nano and 100 h tiny tiers. | RGB, bilingual atomic actions, and estimated hand/camera pose | Custom terms allow research and commercial use with attribution; MANO-derived files carry additional conditions. | Fine-grained actions, hand geometry and low-cost capture | Sample the nano manifest and check pose fields, terms and provenance. | L3. Keep upload and preprint dates separate, and do not add sample tiers to the main release. |

## 6.2 Tiers B/C/D: Benchmarks, layers, engineering samples and watch list

| Resource | Tier | Year | Ego viewpoint | Scale or current count | Modalities or supervision | Value | First integration step | Verification notes |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| [EPIC Fields][src-epic-fields] | B: Derived geometry | 2023 | 🧩 Derived from [EPIC-KITCHENS][src-epic-kitchens-100] | About 7.5 GB base, 91.6 GB sparse/raw [COLMAP][src-colmap] and 133 GB dense registered frames | Camera poses, point clouds and 3D reconstruction assets | Geometry and poses for EPIC-KITCHENS-100 | Get the 7.5 GB base and pair it with the source videos. | Count source video hours once. |
| [EGTEA Gaze+][src-egtea-gaze] | B: Gaze and action benchmark | 2018/2020 | ✅ Ego | 28 h, 86 sessions, 32 subjects, 10,321 action instances, 20 GB trimmed and 28 GB raw downloads | Video, gaze, hand masks, action labels | Gaze-conditioned recognition, intent and attention ablations | Obtain trimmed clips, gaze, labels and masks through a verified distribution route. | The old data index did not respond. The 20/28 GB package sizes are historical; see the authors' paper. |
| [GTEA][src-gtea] | B: Historical benchmark | Classic | ✅ Ego | Seven activity types, four subjects. Distinguish the newer 71-class and older 61-class labels. | First-person cooking video and actions | Reproduction, sanity checks and small model tests | Download video and labels, then confirm the label version. | Small scope, lower priority than [EGTEA Gaze+][src-egtea-gaze]. |
| [GTEA Gaze][src-gtea-gaze-gtea-gaze] | B: Small gaze benchmark | Classic | ✅ Ego | 17 sequences, 14 subjects, Tobii tracking glasses | First-person video, gaze and actions | Gaze prediction, attention transitions and historical comparison | Get the main package and inspect train/test. | Best suited to small-scale gaze-aware tests. |
| [Reading in the Wild][src-reading-in-the-wild] / RitW | B/A: Reading and gaze recordings | 2025 | ✅ Project Aria ego | 100 h reading and non-reading, 111 participants, Seattle and Columbus subsets | Ego RGB, 60 Hz gaze, head pose, audio, IMU, magnetometer and barometer | Reading, text interaction, contextual AI and wearable assistants | Start with a small city subset and verify reading/non-reading labels. | Useful for gaze, text and contextual AI beyond the reading benchmark. |
| [EgoAVU][src-egoavu] | B: Audiovisual QA and instructions | 2026 | 🧩 Inherits from [Ego4D][src-ego4d] | About 3M instruction QA items plus 3K verified questions | Video, audio, objects, actions and QA | First-person audiovisual MLLM training and evaluation | Start with the benchmark split and map rights for the source videos. | Ego4D terms apply to the upstream media. |
| [EgoSound][src-egosound] | B: Sound understanding | 2026 | 🧩 Derived from [Ego4D][src-ego4d] and [EgoBlind][src-egoblind] | 900 videos, 7,315 verified QA pairs, roughly 38.5 GB | Video, audio and QA | Egocentric sound grounding, localization and causal reasoning | Align audio, video and QA. | Specialized evaluation rather than a primary training source. |
| [EgoGazeVQA][src-egogazevqa] | B: Gaze-guided VQA | 2025 | 🧩 Source derivative | Clips and QA on the official card. Record storage by revision. | Video, gaze and QA | Measure the value of gaze for intent understanding | Start with VQA ablations. | Evaluation-focused resource. |
| [PRISM-100K][src-prism-100k] | B: Retail video–text training subset | 2026 | ⚠️ Synchronized ego/exo | 100,000 samples, 25,173 unique clips and 21 tasks | De-identified RGB with retail-related QA and text | Retail VLM and physical-reasoning comparisons | Request access, review CC BY-NC 4.0 and select each view separately. | L3. The [card](https://huggingface.co/datasets/DreamVu/PRISM-100K) lists video and text. |
| [EgoDynamic4D][src-egodynamic4d] | B: Dynamic 4D QA | 2025/2026 | ✅/🧩 Ego 4D | About 927K QA pairs and about 45.9 GB hosted | RGB-D, camera pose, instance masks, 4D boxes and QA/reasoning | Dynamic 4D scene reasoning | Use as a specialized reasoning benchmark. | Useful for reasoning and evaluation more than general pretraining. |
| [EgoNight][src-egonight] | B: Low-light benchmark | 2025/2026 | ✅/S Ego | 90 real videos plus synthetic/Oxford variants and 3,658 VQA pairs | Low-light video, VQA, depth and day/night alignment | Low-light robustness | Establish a separate low-light test split. | Small targeted test set. |
| [HD-EPIC][src-hd-epic] | B: Separately collected dense benchmark | 2025 | ✅ Head-mounted Aria kitchen video | 41 h, 59.4K actions, 50.9K audio events, 19.9K object trajectories and 26.6K questions | RGB, audio, object motion, digital twins and VQA | Fine action, sound, geometry and language grounding | Get official labels and record the project and Bristol archive terms individually. | L3. The independently collected dataset has differing project and archive terms; see §13. |
| [Gen-EgoData][src-gen-egodata] | D: Engineering sample | 2026 | ✅ Head-mounted ego, small MCAP set | 500 samples, 4.23 h, 10 household tasks | MCAP, ego SLAM, observations, actions, metadata and four levels of task semantics | Loader, visualization, timelines and skill structure | Choose a few MCAP files from the [pinned JD mirror](https://huggingface.co/datasets/jdopensource/Gen-EgoData/tree/9a902d46a82cd96856d2f8c54f445d4c3671cb97/Domestic_Services) and inspect topics. | L3. Mirror card: CC BY-SA 4.0. Original endpoint returned HTTP 401 anonymously. Mirror lists 500 MCAP files, about 47.64 GB. Check human movement versus robot-command fields. |
| [EgoLife / EgoLifeQA][src-egolife-egolifeqa] | A/B: Mixed recordings and long-context QA | 2025 | ⚠️ Head-mounted ego with synchronized exo reference | Paper reports about 300 h from six participants living together for one week. Count hosted video and QA separately. | Video, gaze and IMU for capture, long-context QA for evaluation | First-person memory, retrieval and everyday assistants | Check the license and corresponding Hugging Face asset, then align video and QA for one person and day. | L2. Record the card, code and paper terms separately. Sensitive household content. |
| [Ego-1K][src-ego-1k] | B: Multiview reconstruction | 2026 | Wearable camera rig | 956 recordings, 2.3 h of scene time, 490,966 time points, about 5.89M images and 12 camera positions | Six calibrated stereo pairs with pose, intrinsics, extrinsics and scene data | Multiview reconstruction, calibration and spatial consistency | Stream metadata with the quickstart, then select shards by scene. | L3. The [Meta card](https://huggingface.co/datasets/facebook/ego-1k) reports about 18 TB. Image count includes parallel views. |
| [NextMe-800 / NextAct][src-nextme-800-nextact] | A/B: Long-form recordings and benchmark | 2026-10-01 paper; revised 2026-11-28 | Single Aria wearer; one derived component uses [EgoLife][src-egolife-egolifeqa] | 795 h, 527 recordings, 114 recording days and 1,500 NextAct evaluation points. | Approximately 1 fps RGB frames, gaze, audio, transcripts and hierarchical captions | Long-term memory, anticipation and personalization | Academic/research access under CC BY-NC 4.0 on the card; check EgoLife terms and sample frame rate separately. | L3. Record original duration and hosted frame sampling separately. |
| [EgoDepth-Bench][src-egodepth-bench] | B: Geometry benchmark | 2026-11-23 paper; 2026-12-01 announcement | Synchronized multiview egocentric manipulation | 941,233 timestamps, 37 sites, 1,155 recordings and 8.72 h. | Six calibrated RGB views and reference depth reconstructed from five active-infrared stereo modules | Multiview depth and hand/object geometry evaluation | Card lists CC BY-SA 4.0; code lists Apache-2.0. Start with one clip and preserve site splits. | L3. Count synchronized timestamps, recording time and cameras separately. |
| [Ropedia Xperience 2][src-ropedia-xperience-2] | A/B: Wearable recordings, scans and spatial supervision | 2026-11-12 | Wearable fisheye rig and separately captured scene scans | Paper: 1,589 scans and 4,230 recordings totaling 131 h. Hosted first batch: 126 scenes, about 1.07 TB. | Four fisheye views, IMU, four-channel audio, spatial scans and pose | Egocentric spatial understanding, SLAM and reconstruction | CC BY-NC 4.0. Pick one scene from the first batch and inspect registration files. | L3. The card says the first batch does not ship full recording-to-scan registration. |
| [ZEGO][src-zego] | B: Web-derived index and annotations | 2026-11-27 | Head/chest cameras and fixed overhead views; filter by viewpoint | Core: 39,400.16 h / 5,117,314 clips. Clean subset: 21,018.85 h / 2,583,138 clips. | JSON with source-video index, segment and action information | Large-scale retrieval and hand-work research candidate | Host releases JSON under specific research terms; verify video rights source by source. | L3 for annotations. The reported hours refer to indexed source footage; the host does not provide the raw videos. |
| [EgoCARBS][src-egocarbs] | B: Acoustic activity benchmark to watch | 2026-11-25 | Head-mounted ego plus synchronized exo | 11.4 h, 15 participants and 4,019 action annotations. | Active acoustics on glasses and watch, audio, IMU and ego/exo video | Kitchen action understanding and wearable sensing comparison | Project shows examples; data and code remain marked as coming soon. | L1. Await an accessible distribution and its terms. |
| [OpenEgo][src-openego] | C: Integration layer and API | 2025 | 🧩 Integration of existing recordings | Six ego sources, 1,107 h, 119.6M frames, 344.5K recordings, 290 tasks and 600+ environments in the paper | RGB, standardized MANO poses, metadata and intent-aligned action primitives | Common data access for VLA and imitation learning | Test DataProvider and confirm source licenses one by one. | MIT code license applies to code. Data follows the [EgoDex][src-egodex], [HOI4D][src-hoi4d], [HoloAssist][src-holoassist], [HOT3D][src-hot3d] and other upstream terms. |
| [EgoScale][src-egoscale] | C: Method and training recipe | 2026 | 🧩 Human ego training corpus | Project and paper report 20,854 h of action-labeled human ego video used for VLA pretraining | Wrist motion, retargeted dexterous actions and human-to-robot mid-training | Scaling and dexterous transfer research | Follow the method, with separate tracking of any data release. | Full training-data access is unconfirmed. |
| [Aria Gen 2 Pilot Dataset][src-aria-gen-2-pilot-dataset] / A2PD | C: New-device capture reference | 2025/2026 | ✅ Multi-participant Gen 2 ego | Four people recorded synchronized daily activities with raw sensors, real-time perception and offline MPS | Gen 2 sensors, on-device perception and offline outputs | Smart glasses, contextual AI and robotics capture design | Run the official loader or viewer and record sensor configuration. | Track as a recent capture reference and keep its statistics separate from primary datasets. |
| [TASTE-Rob][src-taste-rob] | D: Fixed-view comparison | 2025 | Fixed camera simulating a head-worn viewpoint | 100,856 pairs, about 1.55 TB in the release repository | RGB hand–object videos and task language | Fixed-view video generation and imitation baseline | Check application and ModelScope terms, then sample after approval. | L2. Catalog as fixed-view. Check camera motion and action fields before training. |
| [DROID][src-droid] | D: Real-robot engineering comparison | 2024/2025 | ⚠️ Mixed robot wrist and external views | About 76,000 demonstrations or 350 h, 564 scenes and 86 tasks counted by instruction verb | Franka Panda, two external stereo rigs and one wrist stereo rig, joint/end-effector/gripper states and actions, and language instructions | Real-robot action interfaces, multiview perception and generalization | Use the [100-episode RLDS sample](https://github.com/droid-dataset/droid/blob/main/docs/the-droid-dataset.md), about 2 GB. Check raw and calibration bundles for geometry tasks. | L3. Full data CC BY 4.0, about 1.7 TB RLDS and 8.7 TB raw stereo. Count wrist footage separately. [Project](https://droid-dataset.github.io/) · [Paper and terms](https://arxiv.org/html/2403.12945) |
| [Open X-Embodiment][src-open-x-embodiment]（OXE） | C: Cross-embodiment integration | 2023/2024 | ⚠️ Varies by subset, including wrist and workspace views | Initial release reported 1M+ robot trajectories from 22 embodiments, integrating 60 datasets from 34 labs | RLDS episodes, RGB, robot state, actions and language, with subset-specific fields | Cross-embodiment training, action mapping and format comparison | Use the [repository's access instructions](https://github.com/google-deepmind/open_x_embodiment#dataset-access) to pick one wrist-view subset with documented action units and test it in Colab. | L3. Apache-2.0 for software, CC BY 4.0 for other materials in the repository. Check upstream terms, versions and provenance by subset to avoid duplicate counts. [Scale](https://robotics-transformer-x.github.io/) · [License](https://github.com/google-deepmind/open_x_embodiment#license-and-disclaimer) |
| [Universal Manipulation Interface（UMI）][src-universal-manipulation-interface-umi] | C/D: Capture method and engineering sample | 2024 | Hand-held GoPro on the gripper, tracked as hand-eye | Paper's cup-arrangement experiment used 1,400 demonstrations at 30 locations and 12 collection person-hours. Public video duration not stated. | Gripper video, raw GoPro IMU, estimated camera/gripper poses, relative end-effector trajectories and gripper width | Test how handheld demonstrations become robot-policy supervision | Use the [original examples or cup Zarr](https://github.com/real-stanford/universal_manipulation_interface#training-diffusion-policy) and record the action definitions and frames. | L3. A person held the gripper during demonstrations. Physical robot deployment is measured separately. Code is MIT; separate dataset terms were not found. [Project](https://umi-gripper.github.io/) · [Cup experiment](https://arxiv.org/html/2402.10329#S6) |

Accessible volume in the A/B/C/D tables is based on asset-specific evidence. See §18 for open items and §19 for primary sources for candidates that appear elsewhere in the task matrices.

[BabyView][src-babyview] also has a recent release. The October 2026 release (2026.1) contains 2,701 h from 50 children and is controlled through Databrary. Track the status of 2026.2 and total collected hours separately.

---

# 7. Weighted scoring and priorities

## 7.1 Scoring dimensions

| Dimension | Weight | Score of 5 | Score of 1 |
| --- | --- | --- | --- |
| Modality coverage | 20% | Broad coverage of RGB, audio, depth, IMU, hand and body tracking, pose, and language | RGB or text only |
| Action supervision | 20% | Hand or wrist motion, action primitives, task segments, or transferable action representations | No action supervision or only weak captions |
| Scale and diversity | 15% | Many hours, tasks, scenes, and participants across domains | Small, single-scene data |
| Geometry and physics | 15% | Depth, SLAM, pose, point clouds, 4D boxes, or object-state changes | No geometry or weak spatial and temporal continuity |
| Language supervision | 10% | High-quality narration, captions, QA, procedures, CoT, or CoTT | No text or weak automated labels |
| Access and licensing | 10% | Open downloads, permissive terms, and few commercial-use constraints | Gated, noncommercial, or limited redistribution |
| Engineering readiness | 10% | Documented schema and splits, sample data, and a loader | Unclear schema or difficult downloads |

## 7.2 Weighted scores (1–5)

The total is the sum of the seven scores multiplied by their weights in §7.1, rounded to two decimal places. Scores set the order for verification. A dataset must have terms that permit the intended use to qualify. The scores are relative to the other entries in this report.

| Dataset | Modality coverage | Action supervision | Scale and diversity | Geometry and physics | Language supervision | Access and licensing | Engineering readiness | Weighted total | Assessment |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| [Xperience-10M][src-xperience-10m] | 5 | 5 | 5 | 5 | 4 | 1 | 3 | 4.30 | Broad multimodal coverage. Gated noncommercial access and storage costs are the main constraints. |
| [EgoLive][src-egolive] | 5 | 5 | 4 | 5 | 4 | 2 | 3 | 4.25 | Strong manipulation, 3D, and trajectory supervision. Verify current distribution and terms. |
| [EgoVerse][src-egoverse] | 4 | 5 | 5 | 4 | 4 | 3 | 4 | 4.25 | An evolving dataset for human-to-robot transfer. Updates require version tracking. |
| [Ego-Exo4D][src-ego-exo4d] | 5 | 4 | 4 | 5 | 4 | 2 | 5 | 4.25 | Strong cross-view, 3D, and skill understanding coverage. Track ego-only and total video hours separately. |
| [EgoDex][src-egodex] | 4 | 5 | 4 | 4 | 4 | 2 | 4 | 4.00 | Detailed tabletop manipulation. [ARKit][src-arkit] estimates and CC BY-NC-ND data. |
| [HoloAssist][src-holoassist] | 4 | 4 | 3 | 3 | 5 | 4 | 4 | 3.80 | Useful for collaborative tasks, instruction following, dialogue, and error correction in physical assistance. |
| [Nymeria][src-nymeria] | 5 | 3 | 4 | 5 | 3 | 2 | 3 | 3.75 | Human motion, multimodal ego recordings, and metric 3D. Full download is on the order of tens of TB. |
| [HOT3D][src-hot3d] | 4 | 5 | 2 | 5 | 2 | 3 | 4 | 3.75 | High-quality 3D hand–object tracking for fine-grained VLA or 3D benchmarks. |
| [IndEgo][src-indego] | 5 | 3 | 3 | 4 | 4 | 4 | 3 | 3.75 | Industrial ego/exo, gaze, audio, and SLAM. Test the updated schema against a download. |
| [MicroAGI01][src-microagi01] | 4 | 4 | 3 | 4 | 4 | 2 | 4 | 3.65 | Household RGB-D manipulation. Check access and no-resale terms. |
| [ADT][src-aria-digital-twin] | 5 | 3 | 2 | 5 | 2 | 3 | 4 | 3.55 | Egocentric data with strong 3D ground truth for geometry, tracking, and segmentation. |
| [HOI4D][src-hoi4d] | 4 | 4 | 3 | 5 | 2 | 2 | 3 | 3.50 | RGB-D hand–object interactions and detailed 4D labels for interaction, pose, and segmentation. |
| [ASE][src-aria-synthetic-environments] | 4 | 2 | 5 | 5 | 1 | 3 | 4 | 3.50 | Large synthetic 3D ego scenes. Label the synthetic domain separately. |
| [Assembly101][src-assembly101] | 3 | 4 | 3 | 4 | 2 | 3 | 3 | 3.25 | Assembly, error, and procedural activities. Filter for egocentric views. |
| [Ego4D][src-ego4d] | 3 | 2 | 4 | 2 | 5 | 2 | 5 | 3.10 | General-purpose first-person data with a mature benchmark ecosystem and limited robot action supervision. |
| [EPIC Fields][src-epic-fields] | 3 | 2 | 2 | 5 | 1 | 4 | 4 | 2.95 | Camera poses and point clouds derived from [EPIC-KITCHENS][src-epic-kitchens-100]. Reuse the source recordings. |
| [Gen-EgoData][src-gen-egodata] | 3 | 3 | 1 | 3 | 3 | 3 | 5 | 2.90 | A small [MCAP][src-mcap] reference for testing loaders and formats. |
| [AEA][src-aria-everyday-activities] | 4 | 2 | 2 | 3 | 2 | 3 | 4 | 2.85 | Daily activities, device synchronization, and always-on vision. Less action supervision than manipulation datasets. |
| [Reading in the Wild][src-reading-in-the-wild] | 4 | 1 | 3 | 3 | 2 | 3 | 3 | 2.70 | Reading, text, gaze, and head-pose signals for contextual AI. |
| [EgoAVU][src-egoavu] | 3 | 1 | 4 | 1 | 5 | 2 | 4 | 2.65 | Audiovisual MLLM data pipeline. Check [Ego4D][src-ego4d] and other upstream terms. |
| [EgoSound][src-egosound] | 3 | 1 | 3 | 1 | 5 | 3 | 4 | 2.60 | Sound understanding benchmark. Training requires the corresponding source video and audio. |
| [EgoGazeVQA][src-egogazevqa] | 3 | 1 | 3 | 1 | 5 | 4 | 3 | 2.60 | Gaze-guided VQA for evaluating intent and attention. |
| [EGTEA Gaze+][src-egtea-gaze] | 3 | 3 | 2 | 1 | 2 | 4 | 3 | 2.55 | Lightweight benchmark with gaze, actions, and hand masks for gaze-aware ablations. |
| [Charades-Ego][src-charades-ego] | 2 | 2 | 2 | 1 | 3 | 4 | 4 | 2.35 | Small paired indoor activity dataset. Filter first-person views for ego-only training. |
| [Egocentric-100K][src-egocentric-100k] | 2 | 1 | 5 | 1 | 1 | 3 | 4 | 2.30 | Large industrial video corpus at low resolution, without audio, geometry, or hand trajectories. |
| [Egocentric-10K][src-egocentric-10k] | 2 | 1 | 4 | 1 | 1 | 3 | 5 | 2.25 | First-person industrial baseline with 1080p RGB as its main modality. |
| [GTEA][src-gtea] / [GTEA Gaze][src-gtea-gaze-gtea-gaze] | 2 | 2 | 1 | 1 | 1 | 4 | 3 | 1.90 | Small historical benchmarks for sanity checks and reproducibility. |
| [SAYCam][src-saycam] | 2 | 1 | 3 | 1 | 1 | 1 | 2 | 1.60 | Rare longitudinal first-person data from children, with substantial ethics and access constraints. |

## 7.3 Recommended priorities by goal

| Goal | Recommended order | Rationale | Use and risks |
| --- | --- | --- | --- |
| Embodied world models / multimodal 4D experience | [Xperience-10M][src-xperience-10m] \> [EgoLive][src-egolive] \> [Ego-Exo4D][src-ego-exo4d] \> [Nymeria][src-nymeria] \> [ADT][src-aria-digital-twin] \> [HOT3D][src-hot3d] \> [HOI4D][src-hoi4d] \> [EgoDynamic4D][src-egodynamic4d] \> [Ego-1K][src-ego-1k] | Xperience-10M covers the most modalities. EgoLive closely reflects real tasks. Ego-Exo4D provides cross-view and 3D coverage. Nymeria, ADT, HOT3D, and HOI4D add human motion, strong ground truth, and hand–object geometry. | Test multimodal synchronization with the Xperience sample, [Gen-EgoData][src-gen-egodata], or an ADT sample before requesting large gated releases. |
| VLA / robot manipulation | [EgoDex][src-egodex] \> [OpenEgo][src-openego] \> [EgoVerse][src-egoverse] \> [EgoLive][src-egolive] \> [HOT3D][src-hot3d] \> [HOI4D][src-hoi4d] \> [MicroAGI01][src-microagi01] \> [Gen-EgoData][src-gen-egodata] | EgoDex provides device-estimated hand and finger poses. OpenEgo standardizes hand poses and action primitives. The EgoVerse and EgoLive papers cover varied tasks in real settings. HOT3D and HOI4D add 3D hand–object signals. | Use [DROID][src-droid] or [OXE][src-open-x-embodiment] as controls for real robot actions. Use Gen-EgoData for testing formats. |
| Large-scale video pretraining | [Egocentric-100K][src-egocentric-100k] \> [Egocentric-10K][src-egocentric-10k] \> [Ego4D][src-ego4d] \> [EPIC-KITCHENS-100][src-epic-kitchens-100] \> [HoloAssist][src-holoassist]. [Charades-Ego][src-charades-ego] archive links respond; current terms and first-person subset readability still need verification. | Pretraining prioritizes scale, scene diversity, and stable segmentation. Ego4D, EPIC, and Charades have mature annotations at smaller scales. | Egocentric-100K/10K lack audio, depth, and hand trajectories. Add manipulation supervision for VLA work. |
| 3D / 4D reconstruction | [Ego-1K][src-ego-1k] \> [EgoDynamic4D][src-egodynamic4d] \> [EgoLive][src-egolive] \> [Ego-Exo4D][src-ego-exo4d] \> [ADT][src-aria-digital-twin] \> [EPIC Fields][src-epic-fields] \> [HOT3D][src-hot3d] \> [HOI4D][src-hoi4d] | Ego-1K has dense multiview captures. EgoDynamic4D supports 4D QA. ADT and EPIC Fields provide geometry and poses. HOT3D and HOI4D focus on hand–object interaction. | Pair EPIC Fields with source [EPIC-KITCHENS][src-epic-kitchens-100] videos and count the source hours once. |
| Audiovisual MLLMs | [EgoAVU][src-egoavu] \> [EgoSound][src-egosound] \> [Ego4D][src-ego4d] \> [HoloAssist][src-holoassist] \> [HD-EPIC][src-hd-epic] | EgoAVU and EgoSound target audiovisual QA. HoloAssist has real collaborative dialogue. HD-EPIC has dense annotations. | Check source media rights and QA data licenses before training. |
| Gaze / attention | [Reading in the Wild][src-reading-in-the-wild] \> [EGTEA Gaze+][src-egtea-gaze] \> [GTEA Gaze][src-gtea-gaze-gtea-gaze] \> [AEA][src-aria-everyday-activities] \> [Ego-Exo4D][src-ego-exo4d] \> [IndEgo][src-indego] \> [EgoGazeVQA][src-egogazevqa] | RitW provides about 100 hours of reading and non-reading activities with 60 Hz gaze and head pose. EGTEA and [GTEA][src-gtea] are established gaze and behavior benchmarks. | Gaze is a sensitive behavioral signal. Review privacy and permitted uses before training or deployment. |
| Long-video memory / agents | [EgoLife][src-egolife-egolifeqa] \> [TeleEgo][src-teleego] \> [Ego-R1][src-ego-r1] \> [EgoTL][src-egotl] \> [Ego4D][src-ego4d] \> [SAYCam][src-saycam] | EgoLife and TeleEgo target wearable assistants. Ego-R1 and EgoTL focus on reasoning and tooling. SAYCam offers a developmental perspective with significant compliance risks. | Exclude recordings involving homes, children, voices, and personal routines from default commercial training approval. |
| Fast engineering validation | Single MCAP from the JD [Gen-EgoData][src-gen-egodata] mirror, [HoloAssist][src-holoassist] labels, and a few [EgoDex][src-egodex] test examples | Manageable sizes, clear schemas, and low access barriers | Test the loader, timestamps, visualization, and field mappings before requesting or downloading TB-scale data. |

New resources have source-based size and access records. Add comparable scores after checking samples and usage terms.

---

# 8. Data capability matrix

> R = raw sensor data. H = human annotations. A = automated annotations. E = estimates. S = synthetic. P = mentioned in the paper, unverified. G = gated. I = inherited from a source dataset. △ = partial or pending verification. — = availability unconfirmed.

| Dataset | RGB video | Audio | Depth | IMU | Gaze | Hand joints / trajectories | Full-body / head pose | Camera intrinsics / calibration | Camera trajectories / SLAM | Point clouds / 3D / 4D | Text / captions | QA / VQA / CoT | Notes |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| [Xperience-10M][src-xperience-10m] | R/G | R/G | R/E/G | R/G | — | R/E/G | R/E/G | R/G | R/E/G | R/E/G | H/A/G | △ | Broadest modality coverage, with gated access. |
| [Egocentric-100K][src-egocentric-100k] | R | — | — | — | — | — | — | R | — | — | — | — | Main JSON files contain technical metadata. Track hand evaluation labels separately. |
| [Egocentric-10K][src-egocentric-10k] | R | — | — | — | — | — | — | R | — | — | — | — | Main release is 1080p industrial video with technical metadata. Evaluation labels are separate. |
| [EgoVerse][src-egoverse] | R | △ | E/△ | △ | △ | E/H/△ | E/△ | R/E | E | △ | H/A | △ | Evolving dataset. Track versions and hashes. |
| [EgoLive][src-egolive] | R | △ | E/A | R | — | E/A | △ | R | E/A | E/A | A/H | △ | 60 fps stereo and real-world tasks. |
| [Stereo-550 / Ego-OSCAR][src-stereo-550-ego-oscar] | R | — | — | R (partial) | — | E/G | — | R | △ | △ | H | — | Stereo RGB and calibration. Check the release component and separate terms for estimated hand poses. |
| [EgoSuite-Open100K][src-egosuite-open100k] | R/G | △ | △ | △ | △ | E/G | E/G | △ | △ | △ | H/A/G | — | Track EgoStandard, EgoPro, and EgoDemo separately. Verify fields in accessible shards. |
| [EgoDex][src-egodex] | R | — | — | — | — | E | E | R | E | — | A | — | Apple Vision Pro / [ARKit][src-arkit] tracking. Confidence varies by field, and a model generates the text. |
| [OpenEgo][src-openego] | I | I/△ | I/△ | I/△ | I/△ | E/A | △ | I/△ | I/△ | I/△ | A/H | △ | Common format across sources. Source terms apply. |
| [MicroAGI01][src-microagi01] | R | △ | R | R | — | R/E | — | R | R/E | △ | H/A | △ | [MCAP][src-mcap] for household manipulation. |
| [IndEgo][src-indego] | R | R | △ | R/△ | R | E/A | △ | R | E/R | R/E | H/A | △ | Industrial ego/exo. |
| [Ego4D][src-ego4d] | R | R/△ | △ | △ | △ | H/A/△ | △ | △ | △ | △ | H/A | H/A | General-purpose first-person benchmark suite. Some modalities are task-specific. |
| [Ego-Exo4D][src-ego-exo4d] | R | R | △ | R | R/E | H/A/E | H/A/E | R | R/E | R/E | H/A | H/A | Mixed views. Record ego/exo explicitly. |
| [EPIC-KITCHENS-100][src-epic-kitchens-100] | R | R/△ | — | — | — | H/A/△ | — | △ | — | I/△ via [EPIC Fields][src-epic-fields] | H | △ | Established kitchen action and anticipation benchmark. |
| [Nymeria][src-nymeria] | R | R | △ | R | R/E | △ | H/E (mocap) | R | E | E | H | — | Track wearers and observers separately. Verify synchronization across devices. |
| [HoloAssist][src-holoassist] | R | R (pitch-shifted) | R | R | R/E | E | E | R | △ | — | H | — | RGB, depth, gaze, head and hand tracking, and IMU are available in separate packages. |
| [ADT][src-aria-digital-twin] | R | △ | R/E | R | R/E | △ | R/E | R | R/E | R/H | △ | — | Strong 3D and digital-twin ground truth. |
| [AEA][src-aria-everyday-activities] | R | R/△ | △ | R | R/E | △ | R/E | R | R/E | R/E | H/A | — | Daily activities with participant synchronization. |
| [ASE][src-aria-synthetic-environments] | S | — | S | S/△ | S/△ | — | S/△ | S | S | S | — | — | Synthetic data. Account for domain shift. |
| [HOI4D][src-hoi4d] | R | — | R | — | — | H/E | — | R | △ | R/H | H/A | — | RGB-D hand–object interaction and 4D annotation. |
| [HOT3D][src-hot3d] | R | △ | △ | R/△ | R/E | H/R | △ | R | R/E | R/H | △ | — | Dense 3D hand–object tracking. |
| [Assembly101][src-assembly101] | R | — | — | — | — | H/E | — | R | △ | H/E | H | — | Eight static and four ego views. Filter for egocentric views. |
| [EPIC Fields][src-epic-fields] | I | I | — | — | — | I/△ | — | R/E | R/E | R/E | I | — | Geometry derived from [EPIC-KITCHENS][src-epic-kitchens-100]. |
| [EGTEA Gaze+][src-egtea-gaze] | R | — | — | — | R | H/△ | — | △ | — | — | H | — | Gaze, hand masks, and actions. |
| [GTEA][src-gtea] / [GTEA Gaze][src-gtea-gaze-gtea-gaze] | R | — | — | — | R/△ | △ | — | △ | — | — | H | — | Small historical benchmarks. |
| [Reading in the Wild][src-reading-in-the-wild] | R | R | — | R | R | — | R/E | R | R/E | △ | H/A | — | Reading, text, gaze, and head pose. |
| [Charades-Ego][src-charades-ego] | R | — | — | — | — | △ | — | — | — | — | H | △ | Paired first and third person. Select first-person recordings. |
| [SAYCam][src-saycam] | R | R | — | — | — | — | — | — | — | — | H/△ | — | Longitudinal head-mounted data from children, with substantial compliance requirements. |
| [Gen-EgoData][src-gen-egodata] | R | △ | △ | △ | — | △ | △ | △ | E | △ | △ | △ | MCAP examples with computed SLAM. Check topics in the actual files. |
| [EgoBrain][src-egobrain] | R | — | — | — | — | — | — | △ | — | — | H/△ | — | The paper reports GoPro video with synchronized 32-channel EEG. Public IMU and gaze are unconfirmed. |
| [Ego-1K][src-ego-1k] | R | — | △ | △ | — | △ | △ | R | E | △ | △ | — | Twelve cameras in six rectified stereo pairs. Count multiview images and sequence duration separately. |
| [EgoAVU][src-egoavu] | I | I/R | — | I/△ | I/△ | I/△ | — | I/△ | — | — | A/H | A/H | Audiovisual QA derived from [Ego4D][src-ego4d]. |
| [EgoSound][src-egosound] | I | R/I | — | I/△ | I/△ | — | — | I/△ | — | — | A/H | A/H | [Ego4D][src-ego4d] and [EgoBlind][src-egoblind]. |
| [EgoNight][src-egonight] | R/S | △ | S/E | △ | △ | △ | — | △ | △ | △ | H/A | H | Nighttime and low-light benchmark. |
| [EgoDynamic4D][src-egodynamic4d] | R/I | △ | R/I | △ | — | △ | △ | R/I | R/E | R/E/A | A/H | A/H | Dynamic 4D QA. |
| [DROID][src-droid] | R (external/wrist) | — | R/E (raw release) | — | — | — | — | R/E | — | Can be derived | H | — | Keep wrist and external streams separate. Joint and end-effector measurements describe robot state. Verify depth and calibration by version. [Project and data specifications](https://droid-dataset.github.io/) · [Paper appendix](https://arxiv.org/html/2403.12945) |
| [Open X-Embodiment][src-open-x-embodiment] (OXE) | I | I/△ | I/△ | I/△ | I/△ | I/△ | I/△ | I/△ | I/△ | I/△ | I/△ | — | Subsets provide their own RLDS episodes. Verify camera views, depth, and language per subset. [Official dataset list](https://github.com/google-deepmind/open_x_embodiment#list-of-datasets) |
| [Universal Manipulation Interface][src-universal-manipulation-interface-umi] (UMI) | R (gripper camera) | — | — | R (raw MP4) | — | E (gripper tip) | — | R (configuration) | E | — | — | — | Handheld demonstrations from a GoPro on the gripper. Raw MP4 IMU supports SLAM. Verify the processed cup-placement [Zarr][src-zarr] fields separately. [Capture method](https://umi-gripper.github.io/) · [Official processing pipeline](https://github.com/real-stanford/universal_manipulation_interface#running-umi-slam-pipeline) |

---

# 9. Annotation and processing matrix for engineering pipelines

| Dataset / system | Video | Camera intrinsics | Audio | IMU | Undistortion | Depth | Camera trajectories | SLAM / point clouds | Subtasks / actions | Interactions / objects | Full-body pose | Hand pose / shape | Integration priorities |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| [Xperience-10M][src-xperience-10m] | 6 streams R/G | R/G | R/G | R/G | R/G | R/E/G | R/E/G | R/E/G | H/A/G | H/A/G | R/E/G | R/E/G | HDF5, storage, gated access, and synchronization checks. |
| [Egocentric-100K][src-egocentric-100k]/10K | Monocular R | R | — | — | Depends on intrinsics and distortion parameters | — | — | — | Main release unconfirmed. Separate evaluation labels. | Main release unconfirmed. Separate evaluation labels. | — | — | [WebDataset][src-webdataset] decoding and technical metadata. Keep evaluation packages and main video separate. |
| [EgoVerse][src-egoverse] | R | R/E | △ | △ | Possible | E/△ | E | △ | H/A | H/A | E/△ | E/H | Release version, episode hash, and [Zarr][src-zarr]/[LeRobot][src-lerobot-mcap-webdataset-zarr]. |
| [EgoLive][src-egolive] | Stereo R | R | △ | R | Required | E/A | E/A | E/A | A/H | A/H | △ | E/A | Data access, authorization, and the stereo, IMU, and caption pipeline. |
| [EgoDex][src-egodex] | R | R | — | — | Depends on the camera model | — | E | — | A | A/△ | E | E | Match MP4/HDF5 from the ZIP archives. Check finger confidence, episode coordinate frames, and generated text. |
| [OpenEgo][src-openego] | I | I/△ | I/△ | I/△ | I/△ | I/△ | I/△ | I/△ | A/H | A/H | △ | E/A | Source-specific terms and a common [MANO][src-mano] hand-pose format. |
| [MicroAGI01][src-microagi01] | RGB-D R | R | △ | R | Possible | R | R/E | R/E | H/A | H/A | — | R/E | [MCAP][src-mcap] topics, Foxglove viewer, and cut/uncut shards. |
| [IndEgo][src-indego] | Ego/exo R | R | R | R/△ | Possible | △ | R/E | R/E | H/A | H/A | △ | E/A | Project Aria, gaze, and industrial task taxonomy. |
| [Ego4D][src-ego4d] | R | △ | R/△ | △ | Possible | △ | △ | △ | H/A | H/A | △ | H/A/△ | Lab22 application, releases, Goal-Step, and annotation mapping. |
| [Ego-Exo4D][src-ego-exo4d] | Ego+exo R | R | R | R | Possible | △ | R/E | R/E | H/A | H/A | R/E | R/E | Multiview synchronization, release v2, the `--views ego` filter, and separate ego-only hours. |
| [EPIC-KITCHENS-100][src-epic-kitchens-100] | R | △ | R/△ | — | Possible | — | Via [EPIC Fields][src-epic-fields] | Via EPIC Fields | H | H/A | — | H/A/△ | Videos and Extended Sequences, action annotations, narration and masks, and ID alignment. |
| [Nymeria][src-nymeria] | R | R | △ | R | Required | △ | R/E | R/E | H/A | △ | R | △ | Project Aria download JSON and sequence filtering. Select wearer, observer, or mocap streams, then estimate storage from the manifest. |
| [HoloAssist][src-holoassist] | R | △ | R | R/△ | Possible | R/△ | △ | △ | H | H/A | △ | E/△ | Start with labels and a few sessions. Audio has been pitch-shifted. Record CDLA-Permissive-2.0 terms. |
| [ADT][src-aria-digital-twin] | R | R | △ | R | Required | R/E | R/E | R/E | H/△ | H/R | △ | △ | Sample sequence and `data_types`. Object models download separately. |
| [AEA][src-aria-everyday-activities] | R | R | R/△ | R | Required | △ | R/E | R/E | H/A | △ | △ | △ | Verify one sequence. Select MPS chunks as needed. |
| [ASE][src-aria-synthetic-environments] | S | S | — | S/△ | Unnecessary for synthetic data | S | S | S | — | S | — | — | Filter by scene ID and mark the synthetic domain. |
| [HOI4D][src-hoi4d] | RGB-D R | R | — | — | Possible | R | △ | R/E | H | H/R | — | H/E | Start with annotations and camera parameters, then add RGB, depth, CAD, and hand poses. |
| [HOT3D][src-hot3d] | Multiview R | R | △ | R/△ | Required | △ | R/E | R/E | H/A | H/R | △ | H/R | Assets and a single sequence, VRS/WebDataset, and expiring JSON links. |
| [Assembly101][src-assembly101] | 12-view R | R | — | — | Possible | — | △ | △ | H | H/A | — | H/E | Use the current Hugging Face manifest to select egocentric views and confirm static/ego camera IDs. |
| [EPIC Fields][src-epic-fields] | I | R/E | I | — | — | — | R/E | R/E | I | I/△ | — | I/△ | Base package. Match source [EPIC-KITCHENS][src-epic-kitchens-100] video IDs. |
| [EGTEA][src-egtea-gaze]/[GTEA][src-gtea]/[GTEA Gaze][src-gtea-gaze-gtea-gaze] | R | △ | — | — | Possible | — | — | — | H | H/△ | — | H/△ | Confirm gaze and action splits and old versus new label versions. |
| [Reading in the Wild][src-reading-in-the-wild] | R | R | R | R | Required | — | R/E | △ | H/A | △ | R/E | — | Seattle/Columbus subsets, reading labels, and 60 Hz gaze alignment. |
| [Charades-Ego][src-charades-ego] | First+third R | — | — | — | Possible | — | — | — | H | △ | — | △ | Start with the 480p release and select first-person recordings. |
| [SAYCam][src-saycam] | R | — | R | — | — | — | — | — | H/△ | △ | — | — | Databrary access, children's privacy, and ethics approval. |
| [Gen-EgoData][src-gen-egodata] | R | △ | △ | △ | Possible | △ | E | △ | △ | △ | △ | △ | MCAP topics, observations/actions/metadata, and skill taxonomy. |
| [DROID][src-droid] | R (2 external stereo rigs and 1 wrist stereo rig) | R/E | — | — | Check raw calibration files | R/E (raw release) | — | Can be derived | R (separate control, execution state, and gripper fields) | H (language instructions) | — | — | Start with the 100-episode RLDS sample. For stereo, depth, or recalibration, match raw files and extrinsics by episode and record `view_type`. [Data documentation](https://github.com/droid-dataset/droid/blob/main/docs/the-droid-dataset.md) · [Calibration details](https://arxiv.org/html/2403.12945) |
| [Open X-Embodiment][src-open-x-embodiment] (OXE) | I (per subset) | I/△ | I/△ | I/△ | Per subset | I/△ | I/△ | I/△ | I (action definitions vary by subset) | I/△ | I/△ | I/△ | Pin the subset and version. Verify units, coordinate frames, and absolute or delta action semantics in RLDS, plus observation camera views and original terms. [Official RLDS documentation](https://github.com/google-deepmind/open_x_embodiment#dataset-access) |
| [Universal Manipulation Interface][src-universal-manipulation-interface-umi] (UMI) | R (gripper camera) | R (configuration) | — | R (raw MP4) | The paper's policy uses fisheye frames directly | — | E | E (SLAM) | E (relative end-effector motion and gripper width) | Cup placement | — | E (gripper tip) | Process raw samples and cup-placement Zarr separately. Check SLAM success, dropped frames, the local timeline, and the end-effector action frame. [Official code and downloads](https://github.com/real-stanford/universal_manipulation_interface) |

---

# 10. General processing pipeline for first-person real-world data

| Stage | Problem to solve | Common inputs | Common methods | Common outputs | Example datasets / projects |
| --- | --- | --- | --- | --- | --- |
| 1. Capture and ingestion | Capture raw ego data reliably and retain context | Head-mounted cameras, phones, AR/VR devices, audio, IMU, eye tracking, and exo cameras | Capture protocols, timestamps, device registration, and scene/task metadata | Raw multimodal sequences and capture metadata | [EgoLive][src-egolive], [EgoVerse][src-egoverse], [Ego-Exo4D][src-ego-exo4d], [AoE][src-aoe], [Xperience-10M][src-xperience-10m], [Aria Gen 2 Pilot][src-aria-gen-2-pilot-dataset] |
| 2. Governance and privacy | Prepare wearable data for sharing, audit, and training | Faces, voices, home and workplace settings, device IDs, and data on children or physiology | Consent, de-identification, face or license-plate blurring, sensitive-data screening, and access control | Data approved for the intended use | [Ego4D][src-ego4d], [Xperience-10M][src-xperience-10m], [EgoBrain][src-egobrain], [Egocentric-100K][src-egocentric-100k], [SAYCam][src-saycam] |
| 3. Temporal organization and episode segmentation | Turn long recordings into units for training | Continuous video, episodes, narration, and task logs | Fixed windows, event triggers, hand–object interactions, and ASR/narration boundaries | Clips, segments, takes, and action chunks | [EPIC-KITCHENS][src-epic-kitchens-100], [EgoLife][src-egolife-egolifeqa], [EgoLive][src-egolive], [EgoDex][src-egodex], [HoloAssist][src-holoassist] |
| 4. Synchronization and calibration | Align cameras and sensors | Ego/exo video, IMU, depth, gaze, and SLAM | Camera calibration, clock synchronization, undistortion, and coordinate transforms | Aligned multimodal sequences | [Ego-Exo4D][src-ego-exo4d], [Ego-1K][src-ego-1k], [Xperience-10M][src-xperience-10m], [MicroAGI01][src-microagi01], [ADT][src-aria-digital-twin]/[AEA][src-aria-everyday-activities]/[HOT3D][src-hot3d] |
| 5. Geometry and trajectory reconstruction | Recover spatial structure and egomotion | RGB, RGB-D, stereo, IMU, intrinsics, and extrinsics | SLAM/VIO, stereo depth, monocular depth, and point-cloud fusion | Camera trajectories, depth, point clouds, and 4D boxes | [EgoLive][src-egolive], [EgoDynamic4D][src-egodynamic4d], [Ego-1K][src-ego-1k], [IndEgo][src-indego], [EPIC Fields][src-epic-fields], [HOI4D][src-hoi4d] |
| 6. Hand, body, and object state | Derive actions and states for robot learning | Hand images, mocap, EMG, object masks, and contact | [HaMeR][src-hamer-mano-wilor]/[MANO][src-mano], hand keypoints, 6D wrist pose, object detection/[SAM2][src-sam-2-colmap-homie], and contact inference | Hand pose and shape, wrist trajectories, and object states | [EgoDex][src-egodex], [OpenEgo][src-openego], [EgoLive][src-egolive], [EgoVerse][src-egoverse], [HOT3D][src-hot3d], [HOI4D][src-hoi4d], [EgoEMG][src-egoemg] |
| 7. Language and semantics | Turn video into semantic supervision | ASR, narration, metadata, and hand–object states | ASR, translation, verb/noun parsing, captioning, and LLM/VLM generation | Captions for tasks, subtasks, actions, and objects, plus instructions and procedures | [Xperience-10M][src-xperience-10m], [EgoAVU][src-egoavu], [EgoThinker][src-egothinker], [EgoLife][src-egolife-egolifeqa], [TASTE-Rob][src-taste-rob] |
| 8. QA, VQA, and CoT | Build training and evaluation supervision for MLLMs | Clips, captions, audio, gaze, trajectories, and object states | QA templates, LLM generation with human verification, CoT/CoTT, and grounding in evidence | QA pairs, VQA benchmarks, and reasoning traces | [EgoAVU][src-egoavu], [EgoSound][src-egosound], [EgoGazeVQA][src-egogazevqa], [Ego-R1][src-ego-r1], [EgoNight][src-egonight], [EgoDynamic4D][src-egodynamic4d] |
| 9. Quality control | Detect annotation hallucinations, geometric drift, and timing errors | Automated annotations, multimodal sequences, and manual annotations | Independent review, rule-based checks, reprojection error, temporal consistency, and spot checks of frames | High-confidence samples, error reports, and version records | [EgoAVU][src-egoavu], [EgoSound][src-egosound], [EgoLive][src-egolive], [HD-EPIC][src-hd-epic], [TASTE-Rob][src-taste-rob] fixed-view spot checks |
| 10. Training packaging | Produce data representations that models can consume | Aligned visuals, actions, language, and sensors | HDF5, [MCAP][src-mcap], [WebDataset][src-webdataset], JSONL, Parquet, [Zarr][src-zarr], and [LeRobot][src-lerobot-mcap-webdataset-zarr] | Train/validation/test splits, streaming loaders, and a dataset registry | [Xperience-10M][src-xperience-10m], [Gen-EgoData][src-gen-egodata], [Egocentric-10K][src-egocentric-10k]/100K, [OpenEgo][src-openego], [EgoVerse][src-egoverse] |
| 11. Downstream integration | Match data to the target model capability | Sample streams, benchmarks, and prompt templates | Video pretraining, VLA, IL/RL, VLM SFT, world models, and long-memory QA | Model training sets, evaluation protocols, and leaderboards | [Ego4D][src-ego4d], [EgoAVU][src-egoavu], [EgoVerse][src-egoverse], [EgoLive][src-egolive], [EgoDynamic4D][src-egodynamic4d] |

Record action provenance, human-hand coordinates, and robot control frames in training packages. Group splits and deduplicate by person, device, scene, take, and source dataset. Check clock alignment, calibration, and dropped frames.

---

# 11. Download and integration priorities, with minimum experiment packages

## 11.1 Quick-start datasets

| Priority | Data | First step | Rationale |
| --- | --- | --- | --- |
| P0 | [EgoDex][src-egodex] | Download and read test.zip. Check MP4/HDF5 pairs and hand/finger poses. | Useful for VLA and dexterous manipulation. The manageable test split allows quick verification. |
| P0 | [Gen-EgoData][src-gen-egodata] | Get one [MCAP][src-mcap] from the [pinned JD mirror](https://huggingface.co/datasets/jdopensource/Gen-EgoData/tree/9a902d46a82cd96856d2f8c54f445d4c3671cb97/Domestic_Services). Check observation, action, and metadata topics. | Suitable for inspecting schemas and testing visualization. |
| P0 | [HoloAssist][src-holoassist] | Download the labels, then check which session files are available. | Useful for collaborative assistance and instruction following. Compressed videos are relatively manageable. |
| P1 | [EPIC-KITCHENS-100][src-epic-kitchens-100] + [EPIC Fields][src-epic-fields] base | A few participants or Extended Sequences plus the 7.5 GB base package. | Verify how action annotations align with the derived geometry. |
| P1 | [EGTEA Gaze+][src-egtea-gaze] / [GTEA Gaze][src-gtea-gaze-gtea-gaze] | Use a verified distribution route for video, gaze and labels. | Lightweight tests for gaze-aware models and attention ablations. |

## 11.2 High-value datasets with access prerequisites

| Priority | Data | First step | Risks |
| --- | --- | --- | --- |
| P0 | [Ego4D][src-ego4d] | Follow official documentation to apply through Lab22. After approval, select a small annotation package. | Gated access and multiple benchmark and release versions. |
| P0 | [Ego-Exo4D][src-ego-exo4d] | Apply through Lab22. Then download metadata and annotations and confirm how `--views ego` filters the release. | Total video hours and ego-only hours differ. Processing is complex. |
| P0 | [Nymeria][src-nymeria] | Follow the Project Aria process to select one sequence and distinguish wearers from observers. | Multidevice recordings require substantial storage. Download manifests may expire. |
| P1 | [ADT][src-aria-digital-twin] / [AEA][src-aria-everyday-activities] | Use Project Aria Downloader for a sample or one sequence. | Manage MPS chunks, object models, and `data_types` explicitly. |
| P1 | [HOT3D][src-hot3d] | Request the JSON download list and start with assets and one sequence. | Licensing, VRS tooling, and expiring JSON links. |
| P1 | [HOI4D][src-hoi4d] | Start with annotations and camera files. | File hosts and package structure may increase integration effort. |
| P1 | [Assembly101][src-assembly101] | Select ego views from the official Hugging Face manifest and check asset terms. | Twelve views make the default download large. Apply camera-view filters. |
| P2 | [SAYCam][src-saycam] | Request Databrary authorization. | Children's and household recordings require strict controls and are outside default training approval. |
| P2 | [Charades-Ego][src-charades-ego] | The annotation ZIP and both video TARs respond. Confirm terms before use and select first-person views. | The old project and license URLs redirect to the organization homepage. Video was not downloaded. |

## 11.3 Minimum experiment packages

| Direction | Minimum data combination | Validation goal |
| --- | --- | --- |
| VLA / hand trajectories | [EgoDex][src-egodex] test + [OpenEgo][src-openego] sample or DataProvider + [HOT3D][src-hot3d] sample + [Gen-EgoData][src-gen-egodata] | Test hand poses, action primitives, MCAP, and RGB-D or VRS loaders. |
| World models / 4D | Xperience sample + [EgoDynamic4D][src-egodynamic4d] + [ADT][src-aria-digital-twin] sample + [EPIC Fields][src-epic-fields] base | Verify multimodal synchronization, depth, poses, and 4D representations. |
| Video pretraining | [Egocentric-10K][src-egocentric-10k] subset + [Ego4D][src-ego4d] clips + [EPIC-KITCHENS][src-epic-kitchens-100] small split | Verify [WebDataset][src-webdataset] streaming, video codec throughput, and benchmark compatibility. |
| Audiovisual QA | [EgoAVU][src-egoavu] benchmark + [EgoSound][src-egosound] + [HoloAssist][src-holoassist] labels | Test audiovisual QA prompts and interactive instruction evaluation. |
| Gaze / attention | Small [Reading in the Wild][src-reading-in-the-wild] subset + [EGTEA Gaze+][src-egtea-gaze] + [GTEA Gaze][src-gtea-gaze-gtea-gaze] | Verify gaze alignment and reading/non-reading labels, and run attention ablations. |
| In-house capture | 10–20 episodes recorded with [Quest 3][src-quest-3], a phone, or Aria Gen 2 | Test capture protocols, de-identification, automated annotation, and packaging. |

[DROID][src-droid]'s 100-trajectory RLDS package is a small control set for real robot actions. Align observations, actions, and timesteps for the intended use, and record the reference frames of the gripper, end effector, joints, and camera. For each test, record the download date, version, SHA-256 where available, inputs, successful reads, and field and view checks.

For recently released resources, start with the [Open-AoE][src-open-aoe] nano tier, a small [RekaDaily-10k][src-rekadaily-10k] raw shard or one [EgoDepth-Bench][src-egodepth-bench] site. Request [HubEgo-100K][src-hubego-100k] or [Gen-HumanEgo][src-gen-humanego] for scale, and sample [TouchScale][src-touchscale] when tactile data are needed. For [Wake 100h][src-wake-egocentric-100h], verify current HF access and the placeholder action fields first.

---

# 12. Dataset selection by downstream task

| Downstream goal | First choices | Secondary choices | Lower priority | Rationale |
| --- | --- | --- | --- | --- |
| Video foundation model pretraining | [Egocentric-100K][src-egocentric-100k], [Egocentric-10K][src-egocentric-10k], [Ego4D][src-ego4d] | [EPIC-KITCHENS-100][src-epic-kitchens-100], [HoloAssist][src-holoassist], [HD-EPIC][src-hd-epic] | Small QA benchmarks | Pretraining needs large RGB collections, varied scenes, and consistent segmentation. |
| VLA / robot manipulation | [EgoDex][src-egodex], [OpenEgo][src-openego], [EgoVerse][src-egoverse], [EgoLive][src-egolive], [HOT3D][src-hot3d], [HOI4D][src-hoi4d], [MicroAGI01][src-microagi01] | [Ego-Exo4D][src-ego-exo4d] ego subset, [HoloAssist][src-holoassist], [Gen-EgoData][src-gen-egodata] | QA-only datasets and unfiltered exo/static views | Requires hand trajectories, action primitives, task language, and transferable action representations. |
| Imitation learning / hand trajectories | [EgoDex][src-egodex], [OpenEgo][src-openego], [EgoLive][src-egolive], [HOT3D][src-hot3d], [EgoMimic][src-egomimic] | [EgoVerse][src-egoverse], [HOI4D][src-hoi4d], [Ego-Exo4D][src-ego-exo4d] | [Egocentric-100K][src-egocentric-100k]/10K | The industrial datasets are large but lack hand or action trajectories that can directly supervise a policy. |
| Physical robot action interfaces / hand–eye controls | [DROID][src-droid] and [OXE][src-open-x-embodiment] subsets with measured actions and camera metadata | [UMI][src-universal-manipulation-interface-umi] handheld gripper trajectories | Datasets with only RGB, language, or human hand tracking | Distinguish commanded actions, measured joint/end-effector states, reconstructed handheld motions, and generated labels. |
| World models / physical prediction | [Xperience-10M][src-xperience-10m], [EgoLive][src-egolive], [Ego-Exo4D][src-ego-exo4d], [Nymeria][src-nymeria], [ADT][src-aria-digital-twin], [HOI4D][src-hoi4d], [HOT3D][src-hot3d], [EgoDynamic4D][src-egodynamic4d] | [Ego-1K][src-ego-1k], [IndEgo][src-indego], [ASE][src-aria-synthetic-environments] | Caption- or QA-only data | Requires spatial and temporal continuity, geometry, state changes, and motion signals. |
| 3D / 4D reconstruction | [Ego-1K][src-ego-1k], [EgoDynamic4D][src-egodynamic4d], [Ego-Exo4D][src-ego-exo4d], [EgoLive][src-egolive], [ADT][src-aria-digital-twin], [EPIC Fields][src-epic-fields] | [Xperience-10M][src-xperience-10m], [HOT3D][src-hot3d], [HOI4D][src-hoi4d], [IndEgo][src-indego] | Uncalibrated monocular video | Requires multiple views, depth, poses, point clouds, or 4D boxes. |
| Audiovisual MLLMs | [EgoAVU][src-egoavu], [EgoSound][src-egosound], [Ego4D][src-ego4d], [HoloAssist][src-holoassist] | [HD-EPIC][src-hd-epic] | Data without audio | Requires audio-event grounding and audiovisual QA. |
| Gaze / attention | [Reading in the Wild][src-reading-in-the-wild], [EGTEA Gaze+][src-egtea-gaze], [GTEA Gaze][src-gtea-gaze-gtea-gaze], [AEA][src-aria-everyday-activities], [IndEgo][src-indego], [Ego-Exo4D][src-ego-exo4d] | [EgoGazeVQA][src-egogazevqa] | Data without gaze | Requires fixation points, eye movements, or related attention supervision. |
| Nighttime robustness | [EgoNight][src-egonight] | In-house nighttime recordings | Daytime data | Low-light domain shift needs a dedicated benchmark. |
| Long-video memory / wearable assistants | [EgoLife][src-egolife-egolifeqa], [TeleEgo][src-teleego], [Ego-R1][src-ego-r1], [EgoTL][src-egotl], [Ego4D][src-ego4d] | [SAYCam][src-saycam] and [BabyView][src-babyview] after research and ethics approvals | Short clips | Requires long context, event memory, retrieval, and reasoning. |
| Engineering format validation | [Gen-EgoData][src-gen-egodata], [Xperience-10M Sample][src-xperience-10m-sample], [MicroAGI01][src-microagi01] sample, [EgoDex][src-egodex] test split | Small [HoloAssist][src-holoassist] label sample or a small in-house capture | Full PB-scale release | Test loaders and visualization before considering large downloads. |

---

# 13. Compliance, Licensing, and Commercial Use Risks

Record the access method, dataset license, code license, and restrictions on derivative assets separately. Cost, public download, application requirements, and authorized uses are separate fields. Check the project terms, contract, or applicable subset license separately for commercial training, model delivery, and redistribution. This table summarizes public evidence and verification priorities. Actual use is governed by the applicable version and scope of authorization. Check source media and derived annotations separately.

| Dataset or resource | Face / identity risk | Voice / dialogue risk | Home, workplace, or industrial privacy | Sensitive physiological, child, or behavioral signals | License and commercial restrictions | Redistribution risk | Overall risk | Recommended action |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| [Xperience-10M][src-xperience-10m] | High | High | High | Body motion and activity trajectories | The publisher's data card requires manual review and limits access to approved noncommercial uses. A separate agreement may apply. | High | High | Record the access agreement and asset-level permissions before evaluating training use. [Data card](https://huggingface.co/datasets/ropedia-ai/xperience-10m) |
| [Egocentric-100K][src-egocentric-100k] / 10K | Medium | The data cards list no audio | High in factories | Behavior and workflows | Both data cards list Apache-2.0. Access to files requires sign-in and acceptance of access terms. | Medium | Medium | Save the terms separately for 100K and 10K. Check participants, locations, and visible identifiers. [100K](https://huggingface.co/datasets/builddotai/Egocentric-100K) · [10K](https://huggingface.co/datasets/builddotai/Egocentric-10K) |
| [Ego4D][src-ego4d] | Medium | Medium | Medium | Gaze and similar behavioral signals | Apply through Lab22. Accept the Ego4D agreement to receive time-limited download credentials. | High | Medium–high | Record the agreement, use case, permissions, and credential expiry for the selected files and release. [Official access instructions](https://ego4d-data.org/docs/start-here/) |
| [Ego-Exo4D][src-ego-exo4d] | Medium | Medium | Medium | Gaze, pose, and trajectories | The official access page describes an agreement covering research and commercial uses and restricting activities such as redistribution. | High | Medium–high | Check the signed agreement for training or product use. Separate viewpoints using the manifest. [Official access instructions](https://docs.ego-exo4d-data.org/getting-started/) |
| [EgoDex][src-egodex] | Medium | Low | Tabletop and indoor settings | Hand, finger, and body pose | Apple identifies the data license as CC BY-NC-ND. The example code is covered by the repository LICENSE. | High | Medium–high | Track publication rights separately for source data, recovered samples, and derived annotations. Obtain separate authorization for commercial uses. [Apple repository](https://github.com/apple-aiml-research/ml-egodex) |
| [EPIC-KITCHENS-100][src-epic-kitchens-100] / [EPIC Fields][src-epic-fields] | Medium | Medium | Home kitchens | Object manipulation and camera trajectories | EPIC-KITCHENS-100 lists CC BY-NC 4.0. Check EPIC Fields assets and source videos separately. | Medium–high | Medium–high | Preserve rights to the original videos and record the provenance and file versions of derivatives. Deduplicate before counting. [EPIC-KITCHENS-100](https://epic-kitchens.github.io/2020-100.html) · [EPIC Fields](https://epic-kitchens.github.io/epic-fields/) |
| [HD-EPIC][src-hd-epic] | Medium | Medium | Home kitchens and their digital twins | Gaze, hand masks, and spatial trajectories | The Bristol deposit lists CC BY 4.0. The project download page lists CC BY-NC 4.0. | High | High | Record both notices and the files used. Ask the publisher to clarify the discrepancy and commercial scope in writing. [University deposit](https://data.bris.ac.uk/data/en_GB/dataset/3cqb5b81wk2dc2379fx1mrxh47) · [Project downloads](https://hd-epic.github.io/site/) |
| [Nymeria][src-nymeria] | Medium | Check by package | Daily settings | Body motion, gaze, and IMU | The publisher's data card lists CC BY-NC 4.0. Access follows the Aria process. | High | High | Limit access to the minimum needed. Review permissions before releasing pose or trajectory derivatives. [Project page](https://huggingface.co/datasets/projectaria/Nymeria) |
| [HoloAssist][src-holoassist] | Medium | High, includes spoken instructions | Collaborative task settings | Hand pose, head pose, gaze, and IMU | The project links to CDLA-Permissive-2.0. Check the relevant code repository separately. | Medium | Medium–high | Confirm the intended audio version and data package. Review voice and image examples for privacy before publication. [Project downloads](https://holoassist.github.io/#download) · [CDLA-Permissive-2.0](https://cdla.dev/permissive-2-0/) |
| [ADT][src-aria-digital-twin] / [AEA][src-aria-everyday-activities] / [ASE][src-aria-synthetic-environments] / [HOT3D][src-hot3d] / [A2PD][src-aria-gen-2-pilot-dataset] | Check per dataset | Check per dataset | Scene graphs and spatial maps | Gaze, pose, and SLAM trajectories | Follow the terms for each Aria release and component. Track synthetic ASE data and its terms separately. | High | Medium–high | Distinguish real recordings, geometry assets, synthetic outputs, tools, and download permissions. [Aria datasets](https://explorer.projectaria.com/) |
| [HOI4D][src-hoi4d] | Low to medium | Audio is unlisted among the released modalities | Indoor settings | Hands and actions | The official data project lists CC BY-NC 4.0. Check the toolkit license separately. | Medium–high | Medium–high | Track separate versions and ownership for video, annotations, CAD, and tools. [Project terms](https://hoi4d.github.io/) |
| [Assembly101][src-assembly101] | Medium | Audio is unlisted among the core modalities | Assembly settings | Hand pose and actions | The official project lists CC BY-NC 4.0 and has directed users to Hugging Face since May 2026. | Medium–high | Medium | Record the download version and the mapping between egocentric and static views. [Project page](https://assembly-101.github.io/) |
| [Charades-Ego][src-charades-ego] | Medium | Check each archive | Indoor homes | Activities | Ai2 archives respond. Its old license URL no longer resolves to the terms; confirm current rights. | Medium–high | Medium–high | Preserve official pairs/splits and confirm terms before using videos. |
| [SAYCam][src-saycam] / [BabyView][src-babyview] | High | High | Children and home environments | Child development data | Official access depends on the project, data version, institutional eligibility, and sharing tier. | High | High | Follow institutional ethics requirements and participant consent. Share authorized aggregate statistics and non-identifying metadata in public discussion. [SAYCam data](https://doi.org/10.17910/b7.564) · [BabyView access](https://babyview-project.github.io/access/) |
| [EGTEA][src-egtea-gaze] / [GTEA][src-gtea] / [RitW][src-reading-in-the-wild] / [EgoGazeVQA][src-egogazevqa] | Medium | Check by resource | Homes, reading contexts, and kitchens | Gaze and attention | Check the terms separately for source video, gaze, derived QA, and code. | Medium | Medium–high | Confirm consent and intended use before using the data for attention profiles or product features. [Georgia Tech data](https://ai.stanford.edu/~alireza/GTEA_Gaze_Website/) · [RitW](https://facebookresearch.github.io/projectaria_tools/docs/open_datasets/ritw) |
| [EgoVerse][src-egoverse] | Medium | Check by release | Multiple collection sources | Hand and body motion | Check recording terms by source and version. The project code license applies to code. | Medium–high | Medium–high | Pin the version, source, and record IDs, and retain the license record for each source. [Project page](https://egoverse.ai/) · [Code](https://github.com/GaTech-RL2/EgoVerse) |
| [EgoSuite-Open100K][src-egosuite-open100k] | Medium | Check by shard | Work and daily activities | 3D hand and body motion | The EgoDemo hosting terms specify commercial-training-no-resale-v1.0. | Medium–high | Medium–high | Check training and redistribution rights for each subset. [EgoDemo data card](https://huggingface.co/datasets/LightwheelAI/EgoDemo) |
| [Stereo-550 / Ego-OSCAR][src-stereo-550-ego-oscar] | Medium | Check by shard | Daily activities | IMU and estimated hand pose | The data card lists CC BY 4.0. Commercial use restrictions also apply to hand pose or tracking generated with [WiLoR][src-wilor] / [MANO][src-mano]. | Medium–high | Medium–high | Check the relevant assets separately, including stereo video, calibration, and derived hand poses. [Data terms](https://www.fpvlabs.ai/license) |
| [EgoLive][src-egolive] | Medium | Verify with samples | Work, services, and home activities | Hands and motion | The paper points to a marketplace. The terms and actual availability of marketplace assets are unverified. | Medium–high | Medium–high | Check the use, training, and distribution terms of the selected assets. [Paper](https://arxiv.org/abs/2604.23570) · [Data marketplace](https://robotdata-market.jdcloud.com/console/market) |
| [TASTE-Rob][src-taste-rob] | Medium | Pending | Hand–object tasks | Hands and actions | The official application limits use to noncommercial research and restricts copying and redistribution. The repository includes CC BY-NC 4.0 text. ModelScope distribution terms remain to be checked. | High | Medium–high | Confirm the scope of the agreement for the approved download channel. [Application terms](https://docs.google.com/forms/d/e/1FAIpQLSdOlNnW3t_7TGC2FMDMcIb7jnhRjfynq6xLoz5rJk_i-fl5zQ/viewform) · [Repository terms](https://github.com/GAP-LAB-CUHK-SZ/TASTE-Rob/blob/main/LICENSE) |
| [MicroAGI01][src-microagi01] | Medium | Check by recording group | Homes | Hands and actions | The original Hugging Face URL returns 401 without authentication. The ModelScope card points to maginoresell. | High | High | Obtain the full terms for the release and review training, model delivery, and redistribution separately. [ModelScope](https://www.modelscope.cn/datasets/MicroAGI-Labs/MicroAGI01) |
| [IndEgo][src-indego] | Medium | Medium | Industrial sites and workflows | Gaze and actions | The data card lists CC BY 4.0. Confirm the terms for the individual components and release. | Medium–high | Medium–high | Check for proprietary workflows and identifiable people, equipment, or locations. [Data card](https://huggingface.co/datasets/FraunhoferIPK/IndEgo) |
| [EgoBrain][src-egobrain] / [EgoEMG][src-egoemg] | Medium | Check by resource | Location and personal information | EEG, EMG, and IMU | Confirm access, ethics, and asset-specific licensing for each project. | High | High | Follow physiological and motion data policies and record institutional approval and consent scope. |
| [Gen-EgoData][src-gen-egodata] | Medium | Check by package | Household tasks | Trajectories and actions | The JD mirror card lists CC BY-SA 4.0. The original release URL currently returns 401 without authentication. | Medium | Medium | Record the mirror version actually used and check terms for processed data and redistribution. [Pinned mirror directory](https://huggingface.co/datasets/jdopensource/Gen-EgoData/tree/9a902d46a82cd96856d2f8c54f445d4c3671cb97/Domestic_Services) |
| [DROID][src-droid] / [Open X-Embodiment][src-open-x-embodiment] / [UMI][src-universal-manipulation-interface-umi] | Check by subset | Check by subset | Manipulation and spatial environments | Human demonstrations, trajectories, or robot state | The DROID paper lists CC BY 4.0 for data. Check Open X-Embodiment by subset and UMI by artifact. | Medium to high | Medium | Track data, protocols, tools, and code separately. Record camera viewpoints and robot action fields. [DROID](https://droid-dataset.github.io/) · [Open X-Embodiment](https://github.com/google-deepmind/open_x_embodiment#license-and-disclaimer) · [UMI](https://real.stanford.edu/umi/) |
| In-house capture with [Quest 3][src-quest-3], phones, or Aria Gen 2 | Assess by setting | Assess by setting | High | Gaze, hands, and potentially physiological signals | Review the consent form, third-party presence, venue, and device-service terms. | High | High | Build data minimization, access controls, retention, de-identification, withdrawal, and deletion into the capture workflow. |
| Egocentric video from the web | High | High | Varies by content | Subject to content | Check copyright, platform terms, individual privacy, and authorization for the intended use. | High | High | Record authorization by source and maintain a traceable deletion process. |

Public verification records for restricted data should cite the official access instructions, release version, fields that may be disclosed, and reproducible steps. Log unresolved licensing conflicts, unavailable public links, or unclear terms in Section 18.

---

# 14. Research Groups and Their Data Assets

| Research area | Institutions or teams | Representative datasets or projects | Why it matters |
| --- | --- | --- | --- |
| General-purpose first-person video | University of Bristol, Meta consortium, AllenAI | [EPIC-KITCHENS][src-epic-kitchens-100], [Ego4D][src-ego4d], [Charades-Ego][src-charades-ego], [GTEA][src-gtea]/[EGTEA][src-egtea-gaze] | Provides a foundation for first-person action understanding and benchmarking. |
| Ego/exo and 3D skill understanding | Meta, multi-institution teams, Project Aria | [Ego-Exo4D][src-ego-exo4d], [Ego-1K][src-ego-1k], [ADT][src-aria-digital-twin], [AEA][src-aria-everyday-activities], [ASE][src-aria-synthetic-environments], [HOT3D][src-hot3d], [A2PD][src-aria-gen-2-pilot-dataset] | Multiview capture and research glasses cover spatial blind spots in the first-person view. |
| Dexterous manipulation and VLA | Apple, Georgia Tech, Stanford, UCSD, ETH, NVIDIA, and others | [EgoDex][src-egodex], [EgoVerse][src-egoverse], [OpenEgo][src-openego], [EgoMimic][src-egomimic], [EgoScale][src-egoscale], [TASTE-Rob][src-taste-rob] | Turns human hand activity into supervision for robot learning. |
| Hand-eye capture, real robot actions, and cross-embodiment integration | [DROID][src-droid] collaboration, [Open X-Embodiment][src-open-x-embodiment] Collaboration, Stanford, and others | DROID, OXE, [UMI][src-universal-manipulation-interface-umi] | Supports comparisons of real robot execution, cross-embodiment action compatibility, and human-operated gripper trajectories. |
| Industrial and large-scale first-person capture | Build AI, Fraunhofer, DreamVu, and others | [Egocentric-10K][src-egocentric-10k]/100K, [IndEgo][src-indego], [PRISM-100K][src-prism-100k] (retail vision and language) | Extends coverage from household kitchens to industrial labor, retail, and workflow assistants. |
| Multimodal 4D experience | Ropedia, Meta, robotic data platforms | [Xperience-10M][src-xperience-10m], [EgoLive][src-egolive], [EgoDynamic4D][src-egodynamic4d], [HOI4D][src-hoi4d] | Records sequences of human activity for world models and physical AI. |
| Long-term memory with wearables | [EgoLife][src-egolife-egolifeqa], [TeleEgo][src-teleego], [SAYCam][src-saycam]/[BabyView][src-babyview] communities | EgoLife, TeleEgo, [Ego-R1][src-ego-r1], SAYCam, BabyView | Supports wearable assistants, personal memory, and long-horizon reasoning. |
| Audio, gaze, and low light | Meta, Fudan University, INSAIT, Georgia Tech, Project Aria | [EgoAVU][src-egoavu], [EgoSound][src-egosound], [EgoGazeVQA][src-egogazevqa], [EgoNight][src-egonight], [Reading in the Wild][src-reading-in-the-wild], [EGTEA][src-egtea-gaze]/[GTEA Gaze][src-gtea-gaze-gtea-gaze] | Tests or improves audio, gaze, and low-light capabilities in multimodal LLMs. |
| Low-cost data collection systems | [AoE][src-aoe], [EgoKit][src-egokit], in-house phone/XR/Aria capture | AoE, direct [Quest 3][src-quest-3] capture, EgoKit, [Aria Gen 2 Pilot][src-aria-gen-2-pilot-dataset] | Supports repeatable data collection tailored to a project's requirements. |

---

# 15. In-house Egocentric and Real-world Capture Options

| Option | Equipment cost | Single-operator throughput | Modalities | Annotation cost | Privacy risk | Engineering complexity | Suitable uses | Poor fit |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Phone-based [AoE][src-aoe] | Low | High | Monocular RGB, audio, and IMU | High | High | Medium | Large-scale, coarse-grained collection across daily and work activities | Precise 3D reconstruction, finger motion, or robot control |
| [Quest 3][src-quest-3] or other XR hardware | Medium | Medium | Stereo, depth, hand tracking, IMU, spatial tracking | Medium | Medium–high | Medium–high | VLA, hand trajectories, spatial manipulation, and AR/VR scenarios | Long-duration, low-burden everyday capture |
| GoPro or other head-mounted camera | Low–medium | High | RGB and audio | High | High | Low | Video pretraining, weak supervision, and scene diversity | Precise geometry and action supervision |
| Apple Vision Pro / ARKit-based hardware | High | Medium | RGB, SLAM, and hand, head, and body tracking | Medium | Medium | Medium–high | High-quality hand and body tracking and tabletop manipulation | Low-cost capture at factory or outdoor scale |
| Custom stereo wearable | Medium–high | Medium | Stereo RGB, IMU, intrinsics, estimated depth, and hands | Medium–high | Medium | High | EgoLive-style real-world manipulation, 3D, and trajectory supervision | Rapid scaling on a limited budget |
| Multi-camera rig | High | Low | Multiple views with strong 3D and calibration support | High | Medium | High | 3D/4D reconstruction, neural rendering, and benchmarking | Extended in-the-wild activity capture |
| Aria Gen 2 or comparable research glasses | Medium–high | Medium | RGB, eye tracking, SLAM, IMU, audio, on-device perception, and MPS post-processing | Medium | High | High | Contextual AI, gaze, attention, spatial understanding, wearable assistants, and high-quality multimodal in-house data | Low-cost coarse capture or industrial video pretraining that needs no sensitive sensors |
| Video collection from the web | Low | High | Mainly RGB, with inconsistent audio | High | Very high | Medium | Pretraining, retrieval, and weakly supervised research | Commercial training and controlled action supervision |

For comparison with organization tools, [Ego-Capture](https://github.com/EgoOneLabs/Ego-Capture) records Android stereo and IMU sessions. [Ego-Calib-Tools](https://github.com/EgoOneLabs/Ego-Calib-Tools) provides workflows for camera intrinsics, extrinsics, and camera–IMU alignment. A research capture pipeline also needs checks for clock behavior, sampling stability, rigid sensor mounting, task metadata, and the scope of consent.

---

# 16. Recommended Implementation Workflow

## 16.1 Start with Public Data, Then Collect In-house

| Stage | Goal | Recommended action | Output |
| --- | --- | --- | --- |
| P0: Verify assets | Determine which datasets are usable | Apply levels L0–L6 when checking official pages, licensing, schemas, and samples. | Data asset inventory |
| P1: Ingest small samples | Run the loader and visualization | Start with a single [MCAP][src-mcap] from the JD mirror of [Gen-EgoData][src-gen-egodata], the [EgoDex][src-egodex] test package, or [HoloAssist][src-holoassist] annotations. For geometry, also check the [EPIC Fields][src-epic-fields] base package. | Loader, visualization, and field mapping |
| P2: Run a pilot | Test whether the data helps the target task | Choose two or three sources and run a small VLA, world model, or VLM training experiment. | Baseline results and error examples |
| P3: Scale ingestion | Expand to the main datasets | Apply for gated access and set up streaming for [WebDataset][src-webdataset], HDF5, MCAP, [Zarr][src-zarr], or VRS. | Training data lake and version registry |
| P4: Fill gaps in-house | Capture what public data cannot cover | Plan a [Quest 3][src-quest-3], phone, stereo wearable, or Aria Gen 2 capture setup. | In-house egocentric dataset |
| P5: Review compliance and product use | Establish commercial use boundaries | Review legal, compliance, and data security requirements, and assess model-output risks. | Commercial use allowlist |

## 16.2 Suggested Data Lake Fields

| Field | Type | Definition |
| --- | --- | --- |
| dataset_name | string | Canonical dataset name, such as [EgoDex][src-egodex], [Ego-Exo4D][src-ego-exo4d], or [HOI4D][src-hoi4d]. |
| dataset_version | string | Release, download date, commit hash, or data card version. |
| source_url | string | Official source URL. |
| `access_status` | enum | open / gated / agreement / unavailable / unknown |
| `release_scope` | enum | sample / partial / full / unknown. Record independently of access method and reported dataset size. |
| `license_id`, `license_url`, `permitted_use` | string / list | Record terms and authorized uses separately for data, code, annotations, and derivative assets. |
| `view_type`, `camera_mount` | enum / string | head_ego / wearer_other / hand_eye / exo / static / mixed / unknown. Record camera location and whose viewpoint it represents. |
| capture_device | string | Project Aria, Apple Vision Pro, HoloLens, GoPro, [Quest 3][src-quest-3], phone, or another device. |
| is_ego_only | bool | Whether the sample can be used for ego-only training. |
| modality_flags | list | video/audio/depth/imu/gaze/hand/body/slam/pointcloud/text/qa |
| synthetic_flag | bool | Flag synthetic datasets such as [ASE][src-aria-synthetic-environments]. |
| privacy_risk | enum | low / medium / high / critical |
| `asset_id`, `source_dataset`, `checksum` | string | Versioned asset identifier, upstream source, and reproducible manifest or sample checksum. |
| `local_path` | string | Store the path only in the local asset inventory of the team using the data. |
| loader_status | enum | not_started / sample_ok / split_ok / full_ok |
| legal_approval | enum | not_reviewed / research_only / approved / rejected |

---

# 17. Maintenance

| Frequency | Maintenance task | Output |
| --- | --- | --- |
| Monthly | Review Hugging Face, ModelScope, GitHub, and official documentation for changes to licenses, file structure, or download locations. | Update log and verification backlog |
| Monthly | Check [EgoVerse][src-egoverse] episode hashes, [Ego-Exo4D][src-ego-exo4d] releases, [Ego4D][src-ego4d] benchmark packages, and Project Aria download JSON expiry. | Updated pinned versions and data lake registry |
| Quarterly | Add newly released ego, egocentric, wearable, first-person, and embodied datasets. | New entries and an updated timeline |
| Quarterly | Update gated access status: application pending, submitted, approved, sample downloaded, or full release downloaded. | Revised verification levels |
| Every six months | Recalculate weighted scores and reevaluate downstream priorities. | Updated scoring matrix |
| Before each training run | Review dataset licenses, inherited source terms, de-identification, and redistribution restrictions. | Training allowlist |
| Before each in-house capture | Review consent, collection settings, privacy handling, retention, and deletion procedures. | Capture approval record |

Open an issue for an addition, correction, or recheck. Submit the relevant edits and sources in a pull request. Maintainers review the evidence and scope before merging. Record the verification date, version checked, and whether any sample was read. See the [contribution guide](../CONTRIBUTING.md).

---

# 18. Verification Backlog

| Priority | Item | Open verification question | Suggested action |
| --- | --- | --- | --- |
| P0 | [EgoDex][src-egodex] test package | Package integrity, assets covered by the data terms, HDF5 fields, and loader behavior | Compute the checksum, sample 20 episodes, and run the official or an in-house loader. Record the version, public asset ID, and reproducible read steps. |
| P0 | [TASTE-Rob][src-taste-rob] | Application terms, ModelScope asset terms, and whether samples match the fixed-camera description | Check each access agreement and file list. Inspect samples after approval. |
| P0 | [Xperience-10M][src-xperience-10m] | Downloadable content after approval, schema, sample/full split, and scope of noncommercial terms | Apply through the agreement and start with a sample and the [HOMIE][src-homie] toolkit. |
| P0 | [EgoLive][src-egolive] | Marketplace access, charges, license, full or partial download, and schema | Register through the data portal and confirm the authorization scope. |
| P0 | [EgoVerse][src-egoverse] | Release version, episode hashes, download paths, and data agreement | Record the current release, run the GitHub loader, and update stale Scale hashes. |
| P0 | [OpenEgo][src-openego] | Inherited terms from six datasets, download process, and coverage of the unified format | Read a small sample and verify each provider and source dataset license. |
| P0 | [Ego-Exo4D][src-ego-exo4d] | V2 download, ego-only filters, mapping of 221.26 ego hours to total hours, and viewpoint fields | Apply through Lab22 using the official documentation. After approval, download a small package and record the V2 release and CLI version. |
| P1 | [Nymeria][src-nymeria] / [ADT][src-aria-digital-twin] / [AEA][src-aria-everyday-activities] / [HOT3D][src-hot3d] / [ASE][src-aria-synthetic-environments] | Aria download JSON expiry, data types, MPS chunks, VRS reads, and storage budget | Start with a sample, a single sequence, or scene IDs 0–9. Set up Project Aria Tools. |
| P1 | [HoloAssist][src-holoassist] | The project page reports 169 h and the paper reports 166 h. Subset modalities and package layout still need checking. | Download the compressed videos and labels first, and record the data version. |
| P1 | [HOI4D][src-hoi4d] | Current package structure, OneDrive/Baidu availability, the nine-participant count, and completeness of Camera_parameters and Annotations | Start with annotations and camera parameters. Check RGB-D alignment on a sample sequence. |
| P1 | [Assembly101][src-assembly101] / [Charades-Ego][src-charades-ego] | Reliability of ego-only filtering and possible leakage of static or third-person views into training | Record the view_type field and select the egocentric or first-person split during download. |
| P1 | [MicroAGI01][src-microagi01] | Specific maginoresell / No-Resale restrictions and whether terms allow internal model training | Review the license and download a sample. |
| P1 | [Gen-EgoData][src-gen-egodata] | [MCAP][src-mcap] topic coverage, timestamp alignment, and action semantics in the JD mirror | Pin the mirror revision and sample multiple tasks. One file summary lists images, camera metadata, IMU, and VIO pose. Video decoding and loader tests are pending. |
| P2 | [Charades-Ego][src-charades-ego] | Current data license and readability of paired samples | Annotation ZIP and both Ai2 video TARs respond. Locate the current license and run a loader. |
| P1 | [IndEgo][src-indego] | Final file structure and license after reorganization on Hugging Face | Wait for the structure to stabilize or download a sample. |
| P1 | [EgoBrain][src-egobrain] / [EgoEMG][src-egoemg] | Requirements for physiological data and whether training and redistribution are authorized | Apply the dedicated review process for sensitive data. |
| P1 | [Egocentric-100K][src-egocentric-100k]/10K | Gating conditions and any additional restrictions alongside Apache-2.0 | Apply for access and check download speed and shard structure. |
| P2 | [EgoAVU][src-egoavu]/[EgoSound][src-egosound]/[EgoGazeVQA][src-egogazevqa] | Whether source video permissions are needed and how QA files map to video IDs | Start with the benchmark split. |
| P2 | [SAYCam][src-saycam] / [BabyView][src-babyview] | Databrary or ethics approval, allowed uses of children's video, transcript and voice de-identification, and training permissions | Obtain authorization and ethics approval before downloading or training. |
| P2 | [A2PD][src-aria-gen-2-pilot-dataset] / Aria Gen 2 Pilot | Loader, sensor profiles, on-device perception, and compatibility of MPS/offline outputs with Gen 1 | Run the official loader and visualization. Use the results as a reference schema for in-house smart-glasses capture. |
| P2 | [AoE][src-aoe] / [EgoKit][src-egokit] | Reproducing the capture systems and linking the relevant releases | [Open-AoE][src-open-aoe] is downloadable. Check nano/tiny/main terms; retain EgoKit as a capture-system comparator. |
| P0 | [HD-EPIC][src-hd-epic] | The project page and the Bristol archive display different licenses. | Record file package versions and rights provenance. Confirm the applicable terms with the publisher before use. |
| P1 | [EgoSuite-Open100K][src-egosuite-open100k] / [Stereo-550][src-stereo-550-ego-oscar] | Actual readable volume by cache or shard, release changes, equipment, and annotation terms | Select one session that is authorized for use. Separate original footage from algorithmic annotations. |
| P1 | [DROID][src-droid] / [OXE][src-open-x-embodiment] / [UMI][src-universal-manipulation-interface-umi] | Action fields, sensor synchronization, viewpoint, and coordinate conventions | Test small shards or the cup-arrangement [Zarr][src-zarr]. Check reuse terms for each subset. |
| P2 | Additional projects from the original report | [Focus100][src-focus100], [EgoEMG][src-egoemg], [TeleEgo][src-teleego], and [EgoTL][src-egotl] still need selection records. [EgoBrain][src-egobrain] still needs download and read evidence. | Add official papers, data cards, available assets, and terms before assigning experiments. |
| P1 | [HubEgo-100K][src-hubego-100k] / [Wake Egocentric 100h][src-wake-egocentric-100h] / [Gen-HumanEgo][src-gen-humanego] | Scope of approved files, IMU and action fields | Record the gate and file list for the revision, then test one session. |
| P1 | [TouchScale][src-touchscale] / [Awaken-Human][src-awaken-human] / [Ropedia Xperience 2][src-ropedia-xperience-2] | Hosted portions, modalities and applicable permissions | Separate paper totals from hosted batches. Check hands/touch, mono/stereo and registration assets. |
| P2 | [ZEGO][src-zego] / [EgoCARBS][src-egocarbs] | Original video rights and data availability | Check each ZEGO video source and watch for an EgoCARBS release before training use. |

---

# 19. Source directory

The report links to first-party papers, project pages, file listings or access forms. Resource names in the report link directly to their sources. The 2026-12-03 check used anonymous page requests and visible file listings. Notes distinguish a reachable page from gated files, a paper-only result, or source-video rights requiring separate checks.

| Resource | Sources | Notes |
| --- | --- | --- |
| Ego4D | [Project](https://ego4d-data.org/) · [Data documentation](https://ego4d-data.org/docs/) · [Release notes](https://ego4d-data.org/docs/updates/) · [CVPR paper](https://openaccess.thecvf.com/content/CVPR2022/html/Grauman_Ego4D_Around_the_World_in_3000_Hours_of_Egocentric_Video_CVPR_2022_paper.html) | The homepage and documentation use distinct headline figures. v2.1 contains Goal-Step and reorganized videos. |
| Ego4D / Ego-Exo4D access | [Lab22 access](https://www.lab22.ai/ego4d) · [Ego4D access instructions](https://ego4d-data.org/docs/start-here/) · [Ego-Exo4D access instructions](https://docs.ego-exo4d-data.org/getting-started/) | Use the current application portal and verify the terms for the specific resource. |
| Ego-Exo4D | [Project](https://ego-exo4d-data.org/) · [V2 release notes](https://docs.ego-exo4d-data.org/changelog/) · [Download CLI](https://docs.ego-exo4d-data.org/download/) · [CVPR paper](https://openaccess.thecvf.com/content/CVPR2024/html/Grauman_Ego-Exo4D_Understanding_Skilled_Human_Activity_from_First-_and_Third-Person_Perspectives_CVPR_2024_paper.html) | Record total and ego-only video hours separately. CLI selection supports views and file groups. |
| EgoDex | [Apple research](https://machinelearning.apple.com/research/egodex-learning-dexterous-manipulation) · [Downloads and data terms](https://github.com/apple-aiml-research/ml-egodex) · [Paper](https://arxiv.org/abs/2505.11709) | Apple Vision Pro tabletop tasks. Record separate data and example-code terms. |
| EPIC-KITCHENS-100 | [100 h release](https://epic-kitchens.github.io/2020-100.html) · [Annotations](https://github.com/epic-kitchens/epic-kitchens-100-annotations) | First-person kitchen benchmark, download links and CC BY-NC 4.0 statement. |
| EPIC Fields | [Project](https://epic-kitchens.github.io/epic-fields/) · [Code and data documentation](https://github.com/epic-kitchens/epic-fields-code) · [Downloads](https://epic-kitchens.github.io/epic-fields/site) | 3D and pose derivatives of EPIC-KITCHENS-100. |
| HD-EPIC | [Project and statistics](https://hd-epic.github.io/) · [Downloads and terms](https://hd-epic.github.io/site/) · [University of Bristol deposit](https://data.bris.ac.uk/data/en_GB/dataset/3cqb5b81wk2dc2379fx1mrxh47) · [CVPR paper](https://openaccess.thecvf.com/content/CVPR2025/papers/Perrett_HD-EPIC_A_Highly-Detailed_Egocentric_Video_Dataset_CVPR_2025_paper.pdf) · [Bristol research record](https://research-information.bris.ac.uk/en/datasets/hd-epic/) | Separate kitchen capture. The project and the Bristol deposit show differing terms. |
| Nymeria | [Project](https://explorer.projectaria.com/nymeria) · [Data card](https://huggingface.co/datasets/projectaria/Nymeria) · [Tools and instructions](https://github.com/facebookresearch/nymeria_dataset) · [Paper](https://arxiv.org/abs/2406.09905) | Project Aria multiview human movement. Record wearer and observer streams separately. |
| HoloAssist | [Project and modality downloads](https://holoassist.github.io/) · [File layout and annotations](https://holoassist.github.io/data_links/README.html) · [Paper](https://arxiv.org/abs/2309.17024) · [Data license](https://cdla.dev/permissive-2-0/) | The project reports 169 h and the ICCV paper reports 166 h. |
| Aria Digital Twin | [Releases and downloads](https://facebookresearch.github.io/projectaria_tools/docs/open_datasets/aria_digital_twin_dataset/dataset_download) | Published sequences, download categories and 3D assets. |
| Aria Everyday Activities | [Project](https://www.projectaria.com/datasets/aea/) · [Data documentation](https://facebookresearch.github.io/projectaria_tools/docs/open_datasets/aria_everyday_activities_dataset) | Everyday activities, multiple devices and Aria modalities. |
| Aria Synthetic Environments | [Project](https://www.projectaria.com/datasets/ase/) · [Data documentation](https://facebookresearch.github.io/projectaria_tools/docs/open_datasets/aria_synthetic_environments_dataset) | Synthetic first-person views and 3D environments. |
| HOI4D | [Project and data terms](https://hoi4d.github.io/) · [CVPR proceedings paper](https://openaccess.thecvf.com/content/CVPR2022/html/Liu_HOI4D_A_4D_Egocentric_Dataset_for_Category-Level_Human-Object_Interaction_CVPR_2022_paper.html) · [Data documentation](https://github.com/leolyliu/HOI4D-Instructions) | RGB-D hand-object interaction. The official site and proceedings paper report nine participants. |
| HOT3D | [Aria project](https://www.projectaria.com/datasets/hot3D/) · [Project documentation](https://facebookresearch.github.io/hot3d/) · [Tools](https://github.com/facebookresearch/hot3d) | View groups, 3D hand-object state and download tools. |
| Assembly101 | [Project and terms](https://assembly-101.github.io/) · [Current hosting](https://huggingface.co/datasets/cvml-nus/assembly101) · [Download scripts](https://github.com/assembly-101/assembly101-download-scripts) · [CVPR paper](https://openaccess.thecvf.com/content/CVPR2022/html/Sener_Assembly101_A_Large-Scale_Multi-View_Video_Dataset_for_Understanding_Procedural_Activities_CVPR_2022_paper.html) | Eight static cameras and four first-person views. Moved to Hugging Face in May 2026. |
| Reading in the Wild | [Project](https://www.projectaria.com/datasets/reading-in-the-wild/) · [Code and access](https://github.com/facebookresearch/reading_in_the_wild) · [Data documentation](https://facebookresearch.github.io/projectaria_tools/docs/open_datasets/ritw) | Reading recognition, gaze and head pose. |
| Charades-Ego | [Annotations ZIP (~2.4 MB)](https://ai2-public-datasets.s3-us-west-2.amazonaws.com/charades/CharadesEgo.zip) · [480p video TAR (~11.38 GB)](https://ai2-public-datasets.s3-us-west-2.amazonaws.com/charades/CharadesEgo_v1_480.tar) · [Original video TAR (~50.44 GB)](https://ai2-public-datasets.s3-us-west-2.amazonaws.com/charades/CharadesEgo_v1.tar) · [Authors' code](https://github.com/gsig/actor-observer) · [Paper](https://arxiv.org/abs/1804.09626) | Ai2 annotation ZIP and both video TARs respond. The old project and license pages redirect to the Ai2 homepage; current terms require confirmation. |
| SAYCam | [Databrary DOI](https://doi.org/10.17910/b7.564) · [Paper archive](https://pmc.ncbi.nlm.nih.gov/articles/PMC8412186/) | Long-form infant head-camera data. Request access under the relevant release tier. |
| BabyView | [Project](https://babyview-project.github.io/) · [Access instructions](https://babyview-project.github.io/access/) · [Releases and access](https://babyview-project.github.io/dataset/) | October 2026 controlled release 2026.1: 2,701 h from 50 children. Later and cumulative collection figures are separate. |
| OpenEgo | [Code and access](https://github.com/ahadjawaid/openego) · [Paper](https://arxiv.org/abs/2509.05513) | Multisource integration layer. Preserve each upstream source's terms and version. |
| TASTE-Rob | [Project](https://taste-rob.github.io/) · [Release notes](https://github.com/GAP-LAB-CUHK-SZ/TASTE-Rob#-dataset) · [Paper: camera setup](https://arxiv.org/html/2503.11423#S3.SS1) · [Application terms](https://docs.google.com/forms/d/e/1FAIpQLSdOlNnW3t_7TGC2FMDMcIb7jnhRjfynq6xLoz5rJk_i-fl5zQ/viewform) · [ModelScope](https://www.modelscope.cn/datasets/GAP-Lab/TASTE-Rob-Dataset) | Fixed camera modeled after a head-worn view. The official access form limits use to noncommercial research and restricts redistribution. |
| EgoScale | [NVIDIA Research](https://research.nvidia.com/labs/gear/egoscale/) · [Paper](https://arxiv.org/abs/2602.16710) | VLA scaling and human-to-robot method. Distinguish the paper's training mixture from public data. |
| Gen-EgoData | [JD mirror card](https://huggingface.co/datasets/jdopensource/Gen-EgoData) · [Pinned mirror directory](https://huggingface.co/datasets/jdopensource/Gen-EgoData/tree/9a902d46a82cd96856d2f8c54f445d4c3671cb97/Domestic_Services) · [MCAP toolkit](https://github.com/genrobot-ai/das-datakit) | The original route requires authorization. JD's public mirror lists files; one MCAP summary was inspected without decoding videos. |
| Xperience-10M | [Publisher data card and application](https://huggingface.co/datasets/ropedia-ai/xperience-10m) | 4D multimodal experience data requiring approval for noncommercial use. |
| Egocentric-100K | [Publisher data card](https://huggingface.co/datasets/builddotai/Egocentric-100K) | 100,405 h at 256p, no audio, device intrinsics and gated files. |
| Egocentric-10K | [Publisher data card](https://huggingface.co/datasets/builddotai/Egocentric-10K) | 10,000 h at 1080p, no audio, device intrinsics and gated files. |
| EgoVerse | [Project](https://egoverse.ai/) · [Code and data layout](https://github.com/GaTech-RL2/EgoVerse) · [Paper](https://arxiv.org/abs/2604.07607) | Living human-demonstration collection. Record the release and contributing source. |
| EgoLive | [Paper](https://arxiv.org/abs/2604.23570) · [Marketplace (login required)](https://robotdata-market.jdcloud.com/console/market) | Real-world stereo egocentric recordings. The marketplace redirects to login; confirm file access and terms. |
| EgoLife / EgoLifeQA | [Paper](https://arxiv.org/abs/2503.03803) · [Video hosting](https://huggingface.co/datasets/lmms-lab/EgoLife) · [Project code and toolkit](https://github.com/EvolvingLMMs-Lab/EgoLife) | Week-long multi-person capture. Verify video, QA and code terms separately. |
| EgoBrain | [Paper and capture protocol](https://arxiv.org/html/2506.01353#S3) · [Data card](https://huggingface.co/datasets/ut-vision/EgoBrain) | Synchronized EEG and first-person RGB. |
| EgoGazeVQA | [Project](https://taiyi98.github.io/projects/EgoGazeVQA/) · [Data card](https://huggingface.co/datasets/taiyi09/EgoGazeVQA) | Gaze-guided video intention QA. |
| PRISM-100K | [Data card](https://huggingface.co/datasets/DreamVu/PRISM-100K) · [Paper](https://arxiv.org/abs/2603.29281) | Gated retail video-language training subset; card lists CC BY-NC 4.0. |
| MicroAGI01 | [ModelScope card](https://www.modelscope.cn/datasets/MicroAGI-Labs/MicroAGI01) | The original HF route requires authorization. Compare the two published counts on ModelScope before choosing a split. |
| IndEgo | [Publisher data card](https://huggingface.co/datasets/FraunhoferIPK/IndEgo) | Industrial multiview dataset. Check repository structure and components for the chosen revision. |
| Ego-1K | [Publisher data card](https://huggingface.co/datasets/facebook/ego-1k) | 12-camera view groups. Verify each package's modalities and viewpoint. |
| EgoAVU | [Publisher data card](https://huggingface.co/datasets/facebook/EgoAVU_data) | Audio-visual QA. Keep rights for annotations and source media separate. |
| EgoSound | [Publisher data card](https://huggingface.co/datasets/grooLegend/EgoSound) | First-person sound understanding. Verify source-media and annotation terms separately. |
| EgoNight | [Project](https://insait-institute.github.io/EgoNight/) | Low-light egocentric benchmark. |
| EgoDynamic4D | [Publisher data card](https://huggingface.co/datasets/Dancing-Huggingface/EgoDynamic4D) | 4D dynamic scene QA. Distinguish source sequences from derived annotations. |
| Aria Gen 2 Pilot Dataset | [Project](https://explorer.projectaria.com/gen2pilot) · [Data documentation](https://facebookresearch.github.io/projectaria_tools/gen2/research-tools/dataset/pilot/content) | Multimodal pilot for the newer smart-glasses generation. |
| DROID | [Project](https://droid-dataset.github.io/) · [Data documentation](https://github.com/droid-dataset/droid/blob/main/docs/the-droid-dataset.md) · [RSS paper](https://www.roboticsproceedings.org/rss20/p120.html) | Robot actions and camera comparisons. Separate RLDS and raw stereo releases. |
| Open X-Embodiment | [Project](https://robotics-transformer-x.github.io/) · [Code and license statement](https://github.com/google-deepmind/open_x_embodiment#license-and-disclaimer) · [Paper](https://arxiv.org/abs/2310.08864) | Cross-robot demonstrations. Check terms per source and subset. |
| Universal Manipulation Interface (UMI) | [Stanford project](https://real.stanford.edu/umi/) · [Code and hardware instructions](https://github.com/real-stanford/universal_manipulation_interface) · [Paper](https://arxiv.org/abs/2402.10329) | Handheld gripper demonstrations and wrist-view comparison. Check individual artifacts. |
| EgoSuite-Open100K | [First release announcement](https://huggingface.co/blog/LightwheelAI/egosuite-open100k) · [Collection](https://huggingface.co/collections/LightwheelAI/egosuite-open100k) · [EgoDemo card](https://huggingface.co/datasets/LightwheelAI/EgoDemo) | Separate the planned scale, first release and 50-hour sample. Check gating and formats. |
| Stereo-550 / Ego-OSCAR | [Data card](https://huggingface.co/datasets/fpvlabs/stereo-550) · [Data terms](https://www.fpvlabs.ai/license) · [Paper](https://arxiv.org/abs/2608.08285) | Stereo recording and camera-hour counts, dense action labels, hardware and hand-label restrictions. |
| EGTEA Gaze+ | [ECCV paper](https://openaccess.thecvf.com/content_ECCV_2018/html/Yin_Li_In_the_Eye_ECCV_2018_paper.html) | The authors' paper is reachable. The legacy Georgia Tech data index did not respond to our direct check. |
| GTEA | [Author data page](https://ai.stanford.edu/~alireza/GTEA/) | Early cap-mounted recordings of daily activities. |
| GTEA Gaze / GTEA Gaze+ | [Author data page](https://ai.stanford.edu/~alireza/GTEA_Gaze_Website/) | Check gaze, actions and splits separately for the two releases. |
| AoE | [Capture system paper](https://arxiv.org/abs/2602.23893) | Wearable-phone capture system. See Open-AoE for the released dataset. |
| EgoKit | [Author project](https://www.chuange.org/papers/EgoKit.html) · [Paper](https://arxiv.org/abs/2605.16797) | Capture hardware, apps and processing workflow. |
| EgoMimic | [Author project](https://egomimic.github.io/) · [Data files](https://huggingface.co/datasets/gatech/EgoMimic/tree/main) · [Code](https://github.com/SimarKareer/EgoMimic) | Track head-worn human demonstrations separately from robot execution. |
| EgoVLA | [Author project](https://rchalyang.github.io/EgoVLA/) · [Code](https://github.com/CeyaoZhang/EgoVLA) | Ego-to-VLA method; track the underlying training sources individually. |
| Focus100 | [Data card and access](https://huggingface.co/datasets/GlimpseML/Focus100) | 100 first-person driving clips with lab-viewer gaze. Gated; card lists CC BY-NC-SA 4.0. |
| TeleEgo | [Author project](https://teleai-uagi.github.io/TeleEgo/) · [Paper](https://arxiv.org/abs/2510.23981) · [Data card](https://huggingface.co/datasets/David0219/TeleEgo) · [Source and transcripts](https://huggingface.co/datasets/H-oliday/TeleEgo-Source) | Check terms for video, transcripts and code independently. |
| EgoTL | [Author project](https://ego-tl.github.io/) · [Paper](https://arxiv.org/abs/2604.09535) · [Data card](https://huggingface.co/datasets/luuuulinnnn/EgoTL-DATA) | Long-form egocentric video and temporal localization benchmark. |
| Ego-R1 | [Author project](https://egolife-ai.github.io/Ego-R1/) · [Data card](https://huggingface.co/datasets/Ego-R1/Ego-R1-Data) | Long-horizon tool reasoning, QA and CoTT with separate source-video rights. |
| EgoCross | [Author project](https://egocross-benchmark.github.io/) · [Paper](https://arxiv.org/abs/2508.10729) · [Data card](https://huggingface.co/datasets/myuniverse/EgoCross) | Cross-domain ego QA benchmark. Track upstream video rights by domain. |
| EgoThinker | [Paper](https://arxiv.org/abs/2510.23569) · [Current repository](https://github.com/Sage-PhysicalAI/EgoThinker) · [SFT data](https://huggingface.co/datasets/hyf015/EgoThinker-SFT-Dataset) · [Evaluation data](https://huggingface.co/datasets/hyf015/egothinker_eval_dataset) | Egocentric reasoning method and derived data; verify source video separately. |
| EgoEMG | [Paper](https://arxiv.org/abs/2605.05712) · [Release and download instructions](https://github.com/zhenqis123/EgoEMG#prepare-assets) | Egocentric video and EMG; verify sample and full release access separately. |
| EgoFun3D | [Author project](https://3dlg-hcvc.github.io/EgoFun3D/) · [Paper](https://arxiv.org/abs/2604.11038) · [Data card](https://huggingface.co/datasets/3dlg-hcvc/EgoFun3D) | Egocentric reasoning and 3D functional understanding. |
| EgoBlind | [Authors' downloads](https://github.com/doc-doc/EgoBlind#download) · [NeurIPS paper](https://papers.neurips.cc/paper_files/paper/2025/hash/25b9960c8a5bd887eb5476c951260403-Abstract-Datasets_and_Benchmarks_Track.html) | Video for accessibility research. Derived resources retain applicable source terms. |
| Aria Research Kit | [Official tools and device docs](https://facebookresearch.github.io/projectaria_tools/gen2/) · [Application](https://ai.meta.com/aria-application/) | Devices and research tools; datasets are listed separately. |
| HaMeR / MANO / WiLoR | [HaMeR](https://geopavlakos.github.io/hamer/) · [MANO](https://mano.is.tue.mpg.de/) · [WiLoR](https://github.com/rolpotamias/WiLoR) | Hand estimation and parametric models; assess the terms for weights and derivatives separately. |
| SAM 2 / COLMAP / HOMIE | [SAM 2](https://github.com/facebookresearch/sam2) · [COLMAP](https://github.com/colmap/colmap) · [HOMIE toolkit](https://github.com/Ropedia/HOMIE-toolkit) | Engineering tools for segmentation, photogrammetry and wearable data visualization. |
| Quest / Apple Vision Pro / PICO | [Quest camera API](https://developers.meta.com/vr/documentation/android-apps/spatial-sdk/spatial-sdk-pca-overview/) · [Apple ARKit](https://developer.apple.com/documentation/arkit) · [PICO passthrough](https://developer.picoxr.com/document/unity-openxr/passthrough/) | Device sensing and passthrough APIs. Recordable signals depend on OS versions and permissions. |
| LeRobot / MCAP / WebDataset / Zarr | [LeRobot](https://github.com/huggingface/lerobot) · [MCAP](https://mcap.dev/) · [WebDataset](https://github.com/webdataset/webdataset) · [Zarr](https://zarr.dev/) | File formats and loaders used in the engineering workflow. |
| Xperience-10M Sample | [Official sample](https://huggingface.co/datasets/ropedia-ai/xperience-10m-sample) | Check sample terms separately from the controlled full corpus. |
| HubEgo-100K | [Release 3 data card](https://huggingface.co/datasets/HubLabs/HubEgo-100K) · [Files and access](https://huggingface.co/datasets/HubLabs/HubEgo-100K/tree/main) · [First-release paper](https://arxiv.org/abs/2611.21938) | Release 3 totals 30,120 h. Track the paper's first release and the 100,000 h target separately. |
| Wake Egocentric 100h | [100h data card](https://huggingface.co/datasets/wake-inc/egocentric-100h) · [10h sample](https://huggingface.co/datasets/wake-inc/wake-egocentric-10h-sample) · [Publisher's releases](https://wake.inc/datasets/) | Check card, file access and action placeholders separately by release tier. |
| RoboMoCap | [Data card](https://huggingface.co/datasets/BitRobot/robomocap) · [Project](https://bitrobot-foundation.github.io/robomocap/) · [Paper](https://arxiv.org/abs/2611.10994) | Synchronized head, wrist and optical motion-capture streams. |
| RekaDaily-10k | [Raw data card](https://huggingface.co/datasets/RekaAI/RekaDaily-10k-raw) · [Processed data card](https://huggingface.co/datasets/RekaAI/RekaDaily-10k-processed) · [Release announcement](https://reka.ai/news/rekadaily-10k-egocentric-household-manipulation-data) | Raw and derived tiers share video IDs. Filter by viewpoint and IMU coverage. |
| Gen-HumanEgo | [Data card](https://huggingface.co/datasets/genrobot2025/Gen-HumanEgo) · [Files and access](https://huggingface.co/datasets/genrobot2025/Gen-HumanEgo/tree/main) · [Release announcement](https://www.gen-robot.org/blog/gen-human-ego) | Six-view MCAP with hand, depth and task labels. |
| TouchScale | [Data card](https://huggingface.co/datasets/2077AIDataFoundation/TouchScale) · [Project](https://touch-scale.github.io/) · [Paper](https://arxiv.org/abs/2610.10288) | 100 h hosted; 500 h reported in the paper. |
| Awaken-Human | [200h data card](https://huggingface.co/datasets/EngineAI-Embodied/Awaken-Human) · [800h application](https://huggingface.co/datasets/EngineAI-Embodied/Awaken-Human-800h) · [Paper](https://arxiv.org/abs/2611.26420) | The 200h release and 800h application have distinct terms and modalities. |
| Open-AoE | [Hosting and release notes](https://huggingface.co/datasets/inclusionAI/OpenAoE-2000h) · [Data terms](https://huggingface.co/datasets/inclusionAI/OpenAoE-2000h/blob/main/LICENSE) · [Code](https://github.com/ant-research/Open-AoE) · [Paper](https://arxiv.org/abs/2607.14183) | About 2,000 h uploaded. Review separate conditions for MANO-derived assets. |
| NextMe-800 / NextAct | [Data card and access](https://huggingface.co/datasets/mmm8383/NextMe-800) · [Project](https://kkkkawayi.github.io/nextme-800/) · [Paper](https://arxiv.org/abs/2610.01461) | Long-duration lifelog, NextAct and sampled frames. |
| EgoDepth-Bench | [Data card](https://huggingface.co/datasets/genrobot2025/EgoDepth-Bench) · [Release and demos](https://www.genrobot.com/blog/egodepth-bench) · [SDK](https://github.com/Chris004869/EgoDepth-Bench) · [Paper](https://arxiv.org/abs/2611.30734) | Metric depth benchmark with about 940K synchronized frames. |
| Ropedia Xperience 2 | [First-batch data card](https://huggingface.co/datasets/ropedia-ai/Ropedia-Xperience-2) · [Official code](https://github.com/Ropedia/Ropedia-Xperience-2) · [Paper](https://arxiv.org/abs/2611.17060) | The project covers a broader acquisition; use the first-batch manifest for current availability. |
| ZEGO | [Annotation data card](https://huggingface.co/datasets/zatt-ai/ZEGO) · [Paper](https://arxiv.org/abs/2611.37282) | Web-video index and annotations for research use. |
| EgoCARBS | [Project status](https://saif-mahmud.github.io/projects/ego-carbs/) · [Paper](https://arxiv.org/abs/2611.33565) | Public paper and demos; track the upcoming data release. |

The link check found three types of issues. Charades-Ego now links to live Ai2 archive objects and the authors' paper; current terms still need confirmation. The old EGTEA index failed the direct check, so the authors' ECCV paper is linked alongside the reachable author pages for GTEA and GTEA Gaze. The original Gen-EgoData and MicroAGI01 HF routes require authorization; the report links to the reachable JD mirror and ModelScope card instead. The JD Cloud marketplace requires login, which leaves EgoLive file availability unconfirmed. The HD-EPIC deposit timed out on direct checks, so the University of Bristol research record is also linked.

---

# 20. Conclusion

Start integration with the [EgoDex][src-egodex] test split, an [MCAP][src-mcap] from JD's [Gen-EgoData][src-gen-egodata] mirror and a small set of [HoloAssist][src-holoassist] sessions. Use the [DROID][src-droid] sample to test real robot action interfaces. For scaling, select approved splits from [Ego4D][src-ego4d], [Ego-Exo4D][src-ego-exo4d] or Project Aria, preserve version and camera metadata, and measure what your loader actually reads. For your own capture, test timestamps, calibration and task labels before collecting at scale.

Check provenance and version, camera viewpoint, sensor and action semantics, usage permissions, privacy processing, sample-loading evidence and applicable approvals before training. Use issues and pull requests to attach evidence as the report changes.

For recent data, validate a small pipeline with [Open-AoE][src-open-aoe], [RekaDaily-10k][src-rekadaily-10k] or [EgoDepth-Bench][src-egodepth-bench]. Then consider [HubEgo-100K][src-hubego-100k] for scale, [RoboMoCap][src-robomocap] for motion supervision or [NextMe-800][src-nextme-800-nextact] for long time horizons. Check links, file access and terms in section 19 before acquiring any resource.

[src-ego4d]: https://ego4d-data.org/
[src-ego-exo4d]: https://ego-exo4d-data.org/
[src-egodex]: https://machinelearning.apple.com/research/egodex-learning-dexterous-manipulation
[src-epic-kitchens-100]: https://epic-kitchens.github.io/2020-100.html
[src-epic-fields]: https://epic-kitchens.github.io/epic-fields/
[src-hd-epic]: https://hd-epic.github.io/
[src-nymeria]: https://explorer.projectaria.com/nymeria
[src-holoassist]: https://holoassist.github.io/
[src-aria-digital-twin]: https://facebookresearch.github.io/projectaria_tools/docs/open_datasets/aria_digital_twin_dataset/dataset_download
[src-aria-everyday-activities]: https://www.projectaria.com/datasets/aea/
[src-aria-synthetic-environments]: https://www.projectaria.com/datasets/ase/
[src-hoi4d]: https://hoi4d.github.io/
[src-hot3d]: https://www.projectaria.com/datasets/hot3D/
[src-assembly101]: https://assembly-101.github.io/
[src-reading-in-the-wild]: https://www.projectaria.com/datasets/reading-in-the-wild/
[src-charades-ego]: https://arxiv.org/abs/1804.09626
[src-saycam]: https://doi.org/10.17910/b7.564
[src-babyview]: https://babyview-project.github.io/
[src-openego]: https://github.com/ahadjawaid/openego
[src-taste-rob]: https://taste-rob.github.io/
[src-egoscale]: https://research.nvidia.com/labs/gear/egoscale/
[src-gen-egodata]: https://huggingface.co/datasets/jdopensource/Gen-EgoData
[src-xperience-10m]: https://huggingface.co/datasets/ropedia-ai/xperience-10m
[src-egocentric-100k]: https://huggingface.co/datasets/builddotai/Egocentric-100K
[src-egocentric-10k]: https://huggingface.co/datasets/builddotai/Egocentric-10K
[src-egoverse]: https://egoverse.ai/
[src-egolive]: https://arxiv.org/abs/2604.23570
[src-egolife-egolifeqa]: https://arxiv.org/abs/2503.03803
[src-egobrain]: https://arxiv.org/html/2506.01353#S3
[src-egogazevqa]: https://taiyi98.github.io/projects/EgoGazeVQA/
[src-prism-100k]: https://huggingface.co/datasets/DreamVu/PRISM-100K
[src-microagi01]: https://www.modelscope.cn/datasets/MicroAGI-Labs/MicroAGI01
[src-indego]: https://huggingface.co/datasets/FraunhoferIPK/IndEgo
[src-ego-1k]: https://huggingface.co/datasets/facebook/ego-1k
[src-egoavu]: https://huggingface.co/datasets/facebook/EgoAVU_data
[src-egosound]: https://huggingface.co/datasets/grooLegend/EgoSound
[src-egonight]: https://insait-institute.github.io/EgoNight/
[src-egodynamic4d]: https://huggingface.co/datasets/Dancing-Huggingface/EgoDynamic4D
[src-aria-gen-2-pilot-dataset]: https://explorer.projectaria.com/gen2pilot
[src-droid]: https://droid-dataset.github.io/
[src-open-x-embodiment]: https://robotics-transformer-x.github.io/
[src-universal-manipulation-interface-umi]: https://real.stanford.edu/umi/
[src-egosuite-open100k]: https://huggingface.co/blog/LightwheelAI/egosuite-open100k
[src-stereo-550-ego-oscar]: https://huggingface.co/datasets/fpvlabs/stereo-550
[src-egtea-gaze]: https://openaccess.thecvf.com/content_ECCV_2018/html/Yin_Li_In_the_Eye_ECCV_2018_paper.html
[src-gtea]: https://ai.stanford.edu/~alireza/GTEA/
[src-gtea-gaze-gtea-gaze]: https://ai.stanford.edu/~alireza/GTEA_Gaze_Website/
[src-aoe]: https://arxiv.org/abs/2602.23893
[src-egokit]: https://www.chuange.org/papers/EgoKit.html
[src-egomimic]: https://egomimic.github.io/
[src-egovla]: https://rchalyang.github.io/EgoVLA/
[src-focus100]: https://huggingface.co/datasets/GlimpseML/Focus100
[src-teleego]: https://teleai-uagi.github.io/TeleEgo/
[src-egotl]: https://ego-tl.github.io/
[src-ego-r1]: https://egolife-ai.github.io/Ego-R1/
[src-egocross]: https://egocross-benchmark.github.io/
[src-egothinker]: https://arxiv.org/abs/2510.23569
[src-egoemg]: https://arxiv.org/abs/2605.05712
[src-egofun3d]: https://3dlg-hcvc.github.io/EgoFun3D/
[src-egoblind]: https://github.com/doc-doc/EgoBlind#download
[src-aria-research-kit]: https://facebookresearch.github.io/projectaria_tools/gen2/
[src-hamer-mano-wilor]: https://geopavlakos.github.io/hamer/
[src-sam-2-colmap-homie]: https://github.com/facebookresearch/sam2
[src-lerobot-mcap-webdataset-zarr]: https://github.com/huggingface/lerobot
[src-xperience-10m-sample]: https://huggingface.co/datasets/ropedia-ai/xperience-10m-sample
[src-hubego-100k]: https://huggingface.co/datasets/HubLabs/HubEgo-100K
[src-wake-egocentric-100h]: https://huggingface.co/datasets/wake-inc/egocentric-100h
[src-robomocap]: https://huggingface.co/datasets/BitRobot/robomocap
[src-rekadaily-10k]: https://huggingface.co/datasets/RekaAI/RekaDaily-10k-raw
[src-gen-humanego]: https://huggingface.co/datasets/genrobot2025/Gen-HumanEgo
[src-touchscale]: https://huggingface.co/datasets/2077AIDataFoundation/TouchScale
[src-awaken-human]: https://huggingface.co/datasets/EngineAI-Embodied/Awaken-Human
[src-open-aoe]: https://huggingface.co/datasets/inclusionAI/OpenAoE-2000h
[src-nextme-800-nextact]: https://huggingface.co/datasets/mmm8383/NextMe-800
[src-egodepth-bench]: https://huggingface.co/datasets/genrobot2025/EgoDepth-Bench
[src-ropedia-xperience-2]: https://huggingface.co/datasets/ropedia-ai/Ropedia-Xperience-2
[src-zego]: https://huggingface.co/datasets/zatt-ai/ZEGO
[src-egocarbs]: https://saif-mahmud.github.io/projects/ego-carbs/
[src-mano]: https://mano.is.tue.mpg.de/
[src-wilor]: https://github.com/rolpotamias/WiLoR
[src-colmap]: https://github.com/colmap/colmap
[src-homie]: https://github.com/Ropedia/HOMIE-toolkit
[src-quest-3]: https://developers.meta.com/vr/documentation/spatial-sdk/spatial-sdk-pca-overview/
[src-arkit]: https://developer.apple.com/documentation/arkit
[src-pico]: https://developer.picoxr.com/document/unity-openxr/passthrough/
[src-mcap]: https://mcap.dev/
[src-webdataset]: https://github.com/webdataset/webdataset
[src-zarr]: https://zarr.dev/
