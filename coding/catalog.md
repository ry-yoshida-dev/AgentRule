# Catalog

## Overview

Tools published under [ry-yoshida-dev](https://github.com/ry-yoshida-dev), grouped by category topic. [catalog.yml](../.github/workflows/catalog.yml) generates this file daily from the description and topics of each repository; change those on GitHub, not this file.

Give each repository exactly one of these category topics:

- `image`: Image
- `video`: Video
- `audio`: Audio
- `vision-model`: Vision models
- `machine-learning`: Machine learning
- `statistics`: Statistics
- `signal-processing`: Signal and time series
- `optimization`: Assignment, transport, and distance
- `geometry`: Geometry and 3D
- `geospatial`: Geospatial
- `annotation-format`: Annotation formats
- `data-io`: Files and storage
- `config`: Configuration
- `report`: Reports and plots
- `web-app`: Web applications
- `utility`: General utilities

## Image

| Repository | Description |
|---|---|
| [Color](https://github.com/ry-yoshida-dev/Color) | Converts colors between RGB, BGR, hex, HSV, and grayscale, and assigns stable colors to identifiers and ratios. |
| [ImageContainer](https://github.com/ry-yoshida-dev/ImageContainer) | One interface for images held as NumPy arrays, PIL images, or torch tensors, with explicit RGB/BGR/GRAY channel order. |
| [ImageDrawing](https://github.com/ry-yoshida-dev/ImageDrawing) | Draws anti-aliased points, lines, boxes, polygons, masks, and Unicode labels on PIL images or NumPy arrays through one interface over Pillow or OpenCV. |
| [ImageExifExtractor](https://github.com/ry-yoshida-dev/ImageExifExtractor) | Reads Exif metadata, including GPS location and DJI gimbal angles, and writes location, direction, and capture time back into JPEG files. |
| [ImageHash](https://github.com/ry-yoshida-dev/ImageHash) | Perceptual image hashes (pHash, average, block mean, wavelet, and more) and the distances between them. |
| [ImageKeypoint](https://github.com/ry-yoshida-dev/ImageKeypoint) | Keypoint detection, descriptor matching, geometric verification, and optical flow on OpenCV, with every result as NumPy arrays. |
| [ImageRegistration](https://github.com/ry-yoshida-dev/ImageRegistration) | Estimates a perspective transform between two frames by ECC, keypoint matching, or optical flow, and applies it frame by frame to video. |
| [ImageTools](https://github.com/ry-yoshida-dev/ImageTools) | Image size type and resizing by scale, size, side, or padding for PIL images, NumPy arrays, torch tensors, and image containers. |
| [OpenCVUtility](https://github.com/ry-yoshida-dev/OpenCVUtility) | OpenCV flags, such as interpolation and USAC robust estimation, as typed enums resolved to cv2 constants. |
| [SphereImageProcessor](https://github.com/ry-yoshida-dev/SphereImageProcessor) | Remaps fisheye and equirectangular images to other views from a field of view and a rotation. |

## Video

| Repository | Description |
|---|---|
| [OpenCVVideo](https://github.com/ry-yoshida-dev/OpenCVVideo) | OpenCV video reader with random access and prefetch, a writer with frame-index overlays, and a grid combinator. |
| [VideoHandler](https://github.com/ry-yoshida-dev/VideoHandler) | Reads and writes video through one interface over OpenCV and torchcodec (CPU or CUDA), and tiles videos into a grid. |
| [VideoPlayerUI](https://github.com/ry-yoshida-dev/VideoPlayerUI) | Frame-accurate React video player for inspecting footage, with frame-synchronized drawing and live analysis by a Python server. |

## Audio

| Repository | Description |
|---|---|
| [AudioContainer](https://github.com/ry-yoshida-dev/AudioContainer) | Holds waveform samples with their sample rate as NumPy arrays or torch tensors, channel-first, in float or PCM formats. |
| [AudioHandler](https://github.com/ry-yoshida-dev/AudioHandler) | Reads and writes audio through one interface over soundfile and torchcodec, in fixed-size blocks or at random. |
| [AudioPlayer](https://github.com/ry-yoshida-dev/AudioPlayer) | Browser audio player with seeking and pitch-preserving speed control, streamed as seekable WAV by a Python server. |
| [AudioSpectrogram](https://github.com/ry-yoshida-dev/AudioSpectrogram) | STFT and inverse STFT, mel and log-mel spectrograms, MFCC, and Griffin-Lim phase reconstruction on NumPy arrays. |
| [FFmpegInstaller](https://github.com/ry-yoshida-dev/FFmpegInstaller) | Makes FFmpeg available when an application starts, offering to download its shared libraries on Windows. |
| [SpeechRecognition](https://github.com/ry-yoshida-dev/SpeechRecognition) | Writes down speech with the time of every piece of text and makes subtitles, with interchangeable models (Haas-ja, Cohere Transcribe 2, Whisper). |

## Vision models

| Repository | Description |
|---|---|
| [DepthEstimation](https://github.com/ry-yoshida-dev/DepthEstimation) | Monocular depth models, such as Depth Anything and Depth Pro, behind one interface, returning metric or relative depth maps. |
| [ImageEncoding](https://github.com/ry-yoshida-dev/ImageEncoding) | Turns images into global and local features with CNN, ViT, DINOv2, CLIP, SigLIP and person re-identification models, and texts into the joint space of CLIP and SigLIP. |
| [InferenceEngine](https://github.com/ry-yoshida-dev/InferenceEngine) | Task-independent inference: runtime, device, and precision, running PyTorch, ONNX Runtime, or Triton models, and ONNX export. |
| [JointDetection](https://github.com/ry-yoshida-dev/JointDetection) | Gives a tracker the detections of every frame with an optional appearance embedding and pose of each, from models chosen by Hydra and run concurrently. |
| [ObjectDetection](https://github.com/ry-yoshida-dev/ObjectDetection) | Closed-set object detection with D-FINE, RF-DETR, RT-DETR, LW-DETR, and DETR-family checkpoints, dataset class tables, native box formats, GPU-resident results, declared licensing, and a visualizer. |
| [OCR](https://github.com/ry-yoshida-dev/OCR) | Reads horizontal and vertical text in images with interchangeable detection and recognition models (PP-OCRv6, NDL). |
| [OpenVocabularyClassification](https://github.com/ry-yoshida-dev/OpenVocabularyClassification) | CLIP- and SigLIP-family image classifiers behind one interface, with text and image prompts, on PyTorch, ONNX, or Triton. |
| [OpenVocabularyDetector](https://github.com/ry-yoshida-dev/OpenVocabularyDetector) | Open-vocabulary object detectors, such as OWLv2 and Grounding DINO, behind one interface with text and image prompts. |
| [OpenVocabularySegmentation](https://github.com/ry-yoshida-dev/OpenVocabularySegmentation) | Segmentation models of Hugging Face transformers behind interfaces for prompted, promptable, automatic, and video segmentation. |
| [OVIR-GUI](https://github.com/ry-yoshida-dev/OVIR-GUI) | Browser interface to run, compare, and export open-vocabulary classification, detection, and segmentation on images and videos. |
| [PointTracker](https://github.com/ry-yoshida-dev/PointTracker) | Pixel-level point tracking through video with CoTracker3, TAPIR, TAPNext, and AllTracker behind one interface, offline or frame by frame. |
| [PoseEstimation](https://github.com/ry-yoshida-dev/PoseEstimation) | Human pose estimation with ViTPose, RTMPose, RTMW, DWPose, RTMO, and MotionBERT 3D lifting behind one interface, with keypoint layouts, named body parts, typed 2D and 3D poses, and a visualizer. |
| [ReID-Inference](https://github.com/ry-yoshida-dev/ReID-Inference) | Person re-identification feature extraction from checkpoints of several popular codebases, one NumPy file per image. |
| [sam31-tracker](https://github.com/ry-yoshida-dev/sam31-tracker) | Video object tracker of SAM 3.1 for PyTorch and transformers, up to 16 objects in one pass (SAM License of Meta) |
| [Segmentation](https://github.com/ry-yoshida-dev/Segmentation) | Unified interface for supervised semantic, instance and panoptic segmentation models with canonical dataset class sets. |
| [TorchModules](https://github.com/ry-yoshida-dev/TorchModules) | PyTorch inference helpers: device and float16 setup, config-driven torchvision preprocessing, and image datasets. |

## Machine learning

| Repository | Description |
|---|---|
| [AnomalyDetection](https://github.com/ry-yoshida-dev/AnomalyDetection) | Supervised, unsupervised, and zero-shot anomaly detection of feature vectors behind one score and predict API. |
| [ClassReg](https://github.com/ry-yoshida-dev/ClassReg) | scikit-learn classifiers and regressors behind one API, with cross-validated evaluation against a baseline. |
| [Clustering](https://github.com/ry-yoshida-dev/Clustering) | scikit-learn and from-scratch clustering methods behind one API, plus k-reciprocal re-ranking of distances. |
| [DataScaler](https://github.com/ry-yoshida-dev/DataScaler) | Feature scaling built on scikit-learn, with validated configurations and scalers saved without pickle. |
| [DataSplitter](https://github.com/ry-yoshida-dev/DataSplitter) | Train and test splits by k-fold, group, stratified, and time series strategies, returned as indices. |
| [DeepLearningLoss](https://github.com/ry-yoshida-dev/DeepLearningLoss) | Typed PyTorch loss functions grouped by what they compare, with guidance on which suit a learning task. |
| [DensityEstimation](https://github.com/ry-yoshida-dev/DensityEstimation) | Kernel density, Gaussian mixture, and k-NN density estimators behind one API, compared by cross-validation. |
| [FaissWrapper](https://github.com/ry-yoshida-dev/FaissWrapper) | A typed interface for FAISS similarity search that selects the index from a data type, search method, and metric. |
| [HuggingFaceAccount](https://github.com/ry-yoshida-dev/HuggingFaceAccount) | Hugging Face Hub settings held in the program (token, endpoint, cache, offline per call), with login, credentials, and gated-repository access checks. |
| [LanguageModelAPI](https://github.com/ry-yoshida-dev/LanguageModelAPI) | One interface to the Claude, Gemini, GPT, and Grok APIs, switched by configuration, with images, PDFs, tool calls, JSON replies, streaming, and asyncio. |
| [ModelDownloader](https://github.com/ry-yoshida-dev/ModelDownloader) | Downloads model weights declared with their format, license, and origin, refusing unsafe pickles and unpermitted uses, and mirrors redistributable weights to Hugging Face. |
| [ModelLoader](https://github.com/ry-yoshida-dev/ModelLoader) | Loads PyTorch model weights from state dict files and transformers checkpoints without running code from them. |
| [ParameterOptimizer](https://github.com/ry-yoshida-dev/ParameterOptimizer) | Tunes anything built from a DictConfig, given a search space that names only the keys to tune. |
| [TimeSeriesDL](https://github.com/ry-yoshida-dev/TimeSeriesDL) | 87 deep learning models for time series forecasting, classification, and regression behind one PyTorch interface per task. |

## Statistics

| Repository | Description |
|---|---|
| [CorrelationEvaluation](https://github.com/ry-yoshida-dev/CorrelationEvaluation) | Association and agreement metrics between two variables, numeric or categorical, behind one API. |
| [HypothesisTest](https://github.com/ry-yoshida-dev/HypothesisTest) | Statistical hypothesis tests behind one API, returning statistic, p-value, and confidence interval, with multiple comparison correction. |
| [RandomSample](https://github.com/ry-yoshida-dev/RandomSample) | Dependency-free sampling of arrays and streams: weighted, reservoir, Bernoulli, and stratified sampling. |
| [RankingAggregation](https://github.com/ry-yoshida-dev/RankingAggregation) | Combines several rankings, with ties, gaps, and weights, into one consensus ranking. |
| [SampleConsensus](https://github.com/ry-yoshida-dev/SampleConsensus) | Model-independent sample consensus in pure NumPy: RANSAC, MSAC, LMedS and MAGSAC++ with uniform and PROSAC sampling, batched hypotheses, and local optimization. |
| [SurveySchema](https://github.com/ry-yoshida-dev/SurveySchema) | Survey question types and the format of their answers, including why a value is missing, independent of the medium. |
| [Variable](https://github.com/ry-yoshida-dev/Variable) | Defines variables by their measurement properties and tells which aggregations and operations are meaningful for each. |

## Signal and time series

| Repository | Description |
|---|---|
| [ArrayUtility](https://github.com/ry-yoshida-dev/ArrayUtility) | NumPy utilities: groups of rows in packed arrays, read-only views, ring buffers, and exponential moving averages. |
| [Interpolation1d](https://github.com/ry-yoshida-dev/Interpolation1d) | Fills gaps in series observed at irregular integer indices, such as dropped frames, keeping observed values exactly. |
| [KalmanFilter](https://github.com/ry-yoshida-dev/KalmanFilter) | Linear, extended, and unscented Kalman filters with kinematic, CTRV, and custom motion and measurement models. |
| [SignalFilter](https://github.com/ry-yoshida-dev/SignalFilter) | IIR, FIR, and sliding window filters for sampled signals, applied with zero or causal phase. |
| [TimeSeriesIterator](https://github.com/ry-yoshida-dev/TimeSeriesIterator) | Iterates time series data in order of time id, with sampling, start and end ids, and random access. |

## Assignment, transport, and distance

| Repository | Description |
|---|---|
| [DistanceMetric](https://github.com/ry-yoshida-dev/DistanceMetric) | NumPy pairwise, cross, and elementwise distances and similarities, grouped into metric families. |
| [GraphAnalysis](https://github.com/ry-yoshida-dev/GraphAnalysis) | Graph analysis on SciPy sparse matrices: paths, components, spanning forests, flows, matchings, spectra, and centrality, directed or undirected. |
| [LinearAssignment](https://github.com/ry-yoshida-dev/LinearAssignment) | Bipartite assignment on cost or score matrices by the Hungarian, greedy, or mutual optimal method. |
| [OptimalTransport](https://github.com/ry-yoshida-dev/OptimalTransport) | POT optimal transport solvers behind one typed API, returning a transport plan with assignments and barycentric projection. |

## Geometry and 3D

| Repository | Description |
|---|---|
| [BundleAdjustment](https://github.com/ry-yoshida-dev/BundleAdjustment) | Bundle adjustment for cameras of any camera model: Levenberg-Marquardt with the Schur complement, robust losses, fixed parameters, and propagated covariances. |
| [CADHandler](https://github.com/ry-yoshida-dev/CADHandler) | Builds solids from primitives and boolean operations over PythonSCAD and CadQuery, and exports STL, 3MF, and STEP. |
| [CameraParameter](https://github.com/ry-yoshida-dev/CameraParameter) | Camera intrinsics, extrinsics and full camera parameters as arrays for photogrammetry and 3DGS, with COLMAP models and handedness tracking. |
| [CartesianAxis3D](https://github.com/ry-yoshida-dev/CartesianAxis3D) | 3D Cartesian coordinate systems: axes, handedness, forward/right/up orientation, and the conventions of common software. |
| [GaussianSplatting](https://github.com/ry-yoshida-dev/GaussianSplatting) | Trains and renders 3D Gaussian Splatting on Apple Silicon, with interchangeable training engines, msplat and metal-gauss, behind one interface. |
| [Geometry](https://github.com/ry-yoshida-dev/Geometry) | 2D and 3D geometry primitives: points, lines, vectors, bounding boxes, polar coordinates, and surface normals. |
| [HandednessRotation](https://github.com/ry-yoshida-dev/HandednessRotation) | 3D rotations tagged with the handedness of their coordinate frame, so mismatched conventions cannot be composed. |
| [IntrinsicCalibration](https://github.com/ry-yoshida-dev/IntrinsicCalibration) | Camera intrinsics and lens distortion from images of a checkerboard or ChArUco board, with the standard deviation of every parameter. |
| [MultiViewGeometry](https://github.com/ry-yoshida-dev/MultiViewGeometry) | Ray-based minimal solvers for any camera model: relative pose by the five- and eight-point methods, absolute pose by P3P, and triangulation, as sample consensus solvers. |
| [MultiViewStereo](https://github.com/ry-yoshida-dev/MultiViewStereo) | Dense multi-view stereo on PyTorch: pinhole rendering of any camera model, view selection, ACMH/ACMM PatchMatch with a fused Metal kernel, and depth fusion into point clouds. |
| [Projective](https://github.com/ry-yoshida-dev/Projective) | Projective geometry: essential and fundamental matrices, and perspective transforms estimated from point correspondences. |
| [Rotation](https://github.com/ry-yoshida-dev/Rotation) | Immutable 3D rotations as matrices, rotation vectors, and quaternions, single or batched, with closed-form NumPy conversions, Jacobians, means, and vector alignment. |
| [StereoMeasurement](https://github.com/ry-yoshida-dev/StereoMeasurement) | Stereo photogrammetry with any camera model: triangulation, rectification, disparity to depth, and distances and areas with propagated uncertainty. |
| [StructureFromMotion](https://github.com/ry-yoshida-dev/StructureFromMotion) | Incremental structure from motion for any camera model, from keypoints and putative matches to refined cameras and points. |
| [SurfaceReconstruction](https://github.com/ry-yoshida-dev/SurfaceReconstruction) | Screened Poisson and Delaunay graph-cut surface reconstruction with quadric decimation, on PyTorch with Metal kernels |
| [ViewGraph](https://github.com/ry-yoshida-dev/ViewGraph) | Graphs of images linked by verified feature matches: feature tracks, connected components, and maximum spanning forests, with any two-view geometry on the edges. |

## Geospatial

| Repository | Description |
|---|---|
| [AddressCodecJP](https://github.com/ry-yoshida-dev/AddressCodecJP) | Normalizes Japanese addresses and converts them to and from address codes and coordinates of the Address Base Registry. |
| [GeoCoordinate](https://github.com/ry-yoshida-dev/GeoCoordinate) | Geographic coordinates: distances, bearings, GeoJSON, and conversions between JGD2011, plane rectangular, UTM, and Web Mercator. |
| [Georeferencing](https://github.com/ry-yoshida-dev/Georeferencing) | Places 3D reconstructions in the world: tangent frames, explicit heights, Exif GPS and RTK priors, ground control points, and accuracy reports. |
| [OrthoMosaic](https://github.com/ry-yoshida-dev/OrthoMosaic) | DSM, DTM and true orthomosaics from photogrammetry: exact occlusion tracing, graph-cut seamlines, exposure gains, multiband blending and a GDAL-free COG writer |
| [WebMap](https://github.com/ry-yoshida-dev/WebMap) | React map view for web GIS tools, with basemaps of Japan and the world, 3D terrain, and the exact extent shown. |

## Annotation formats

| Repository | Description |
|---|---|
| [ClassificationFormat](https://github.com/ry-yoshida-dev/ClassificationFormat) | Exports single-label and multi-label image classification annotations to common dataset formats. |
| [ObjectDetectionFormat](https://github.com/ry-yoshida-dev/ObjectDetectionFormat) | Exports bounding box annotations to COCO, YOLO, Pascal VOC, and LabelMe formats. |
| [SegmentationFormat](https://github.com/ry-yoshida-dev/SegmentationFormat) | Exports instance segmentation masks to common annotation formats, with polygons that rasterize back exactly. |

## Files and storage

| Repository | Description |
|---|---|
| [FileDownloader](https://github.com/ry-yoshida-dev/FileDownloader) | Downloads files from URLs, Google Drive, and the Hugging Face Hub with sha256 verification, resumable transfers, mirror fallback, archive members, and a download policy. |
| [FileHandler](https://github.com/ry-yoshida-dev/FileHandler) | Saves and loads JSON, pickle, YAML, and HDF5 with format detection and atomic replacement, plus text and XML helpers. |
| [HDF5Container](https://github.com/ry-yoshida-dev/HDF5Container) | Reads and writes hierarchical HDF5 files, with a column store for many small fixed-shape rows. |
| [PDFHandler](https://github.com/ry-yoshida-dev/PDFHandler) | Reads, creates, renders, merges and encrypts PDF files with typed results, and makes scanned pages searchable. |
| [TxtEncoding](https://github.com/ry-yoshida-dev/TxtEncoding) | Converts between bytes and text in Unicode and Japanese encodings, with byte order marks, line endings and encoding detection. |

## Configuration

| Repository | Description |
|---|---|
| [DataclassInitializer](https://github.com/ry-yoshida-dev/DataclassInitializer) | Builds dataclass instances from dictionaries or OmegaConf DictConfig, validating keys and converting nested types. |
| [DictConfigHandler](https://github.com/ry-yoshida-dev/DictConfigHandler) | Typed getters for OmegaConf DictConfig values by dot-notation key, keeping business logic free of OmegaConf. |
| [HydraUI](https://github.com/ry-yoshida-dev/HydraUI) | Shows and edits Hydra configs in a browser, saving edits back to the YAML files with their comments. |

## Reports and plots

| Repository | Description |
|---|---|
| [MatplotlibUtilities](https://github.com/ry-yoshida-dev/MatplotlibUtilities) | Matplotlib plotting behind one graph maker whose options are typed dataclasses checked against Matplotlib signatures. |
| [ReportFormat](https://github.com/ry-yoshida-dev/ReportFormat) | A format for HTML reports written by AI agents: numbered sections, a table of contents, and collapsible headings. |
| [TableFormat](https://github.com/ry-yoshida-dev/TableFormat) | Read-only HTML tables for reports, with horizontal scrolling, aligned numbers, and print support. |

## Web applications

| Repository | Description |
|---|---|
| [ColorPicker](https://github.com/ry-yoshida-dev/ColorPicker) | React controls for choosing colors, color schemes and color maps, for editors of tables, graphs and the like (prototype). |
| [GraphEditor](https://github.com/ry-yoshida-dev/GraphEditor) | Spreadsheet-like editor making Matplotlib graphs in the browser, with every option, code and image export (prototype). |
| [StyleControls](https://github.com/ry-yoshida-dev/StyleControls) | React controls for choosing lines, with the toolbars, popups and menus around them (prototype). |
| [TableEditor](https://github.com/ry-yoshida-dev/TableEditor) | Spreadsheet-like table editor for React applications, with sheets, per-cell fonts and colors, and undo (prototype). |
| [WebAuth](https://github.com/ry-yoshida-dev/WebAuth) | Sign-in for web applications: React screens and a FastAPI server, with email and password or OAuth and OpenID Connect providers. |
| [WebOrganization](https://github.com/ry-yoshida-dev/WebOrganization) | Members, teams and projects for web applications sharing files: a FastAPI server with configurable ways of linking teams and projects. |

## General utilities

| Repository | Description |
|---|---|
| [ArrayType](https://github.com/ry-yoshida-dev/ArrayType) | NumPy array type aliases named by dtype, so one name always means the same dtype across packages. |
| [CommandQueue](https://github.com/ry-yoshida-dev/CommandQueue) | Runs heavy commands of one machine in priority order within a shared memory limit. |
| [DatetimeNormalizer](https://github.com/ry-yoshida-dev/DatetimeNormalizer) | Reads date and time text written in many ways, including Japanese notation, into one canonical value without guessing. |
| [FontLibrary](https://github.com/ry-yoshida-dev/FontLibrary) | Keeps font files in a directory and hands the same fonts to Matplotlib and to web pages (prototype). |
| [IDManager](https://github.com/ry-yoshida-dev/IDManager) | Thread-safe sequential integer IDs with a configurable start and step. |
| [License](https://github.com/ry-yoshida-dev/License) | Describes code, model, and dataset licenses by their terms and assesses whether an intended use is permitted. |
| [ParameterValidator](https://github.com/ry-yoshida-dev/ParameterValidator) | Runtime checks of parameter values that type annotations and range comparisons do not enforce. |
| [ProgressBar](https://github.com/ry-yoshida-dev/ProgressBar) | Renders a progress bar with rich, tqdm, or another library available at runtime, falling back to a plain bar. |
| [PythonEditHistory](https://github.com/ry-yoshida-dev/PythonEditHistory) | Dependency-free undo and redo history of immutable states, kept separately per key. |
| [PythonQueue](https://github.com/ry-yoshida-dev/PythonQueue) | Embeddable job queue with priorities, preemption, resource limits, retries, progress, persistence, and a web API. |
| [TSEditHistory](https://github.com/ry-yoshida-dev/TSEditHistory) | Dependency-free undo and redo history of immutable states, kept separately per key, in TypeScript. |
| [Units](https://github.com/ry-yoshida-dev/Units) | Physical quantities and unit conversion for length, angle, time, speed, mass, temperature, pressure, and more. |
