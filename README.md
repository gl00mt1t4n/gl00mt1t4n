<a href="https://gl00m.dev"><img src="banner.svg" width="100%" alt="gl00m over a Game of Life board fed by commits"></a>

<sub>my commits play game of life up there</sub>

I like systems, ml, quant stuff · [gl00m.dev](https://gl00m.dev)

<pre>projects showcase
<details open><summary><b>bloodspark</b>  neural-net library written from scratch in Blood</summary>    ├── trains MNIST 1.32x faster than PyTorch, 1.67x faster than candle (1 CPU thread)
    ├── zero heap allocations per training step; no Python, C, or BLAS
    ├── Blood · AVX2 · autograd
    └── <a href="https://github.com/gl00mt1t4n/bloodspark">repo</a></details><details><summary><b>hexorcist</b>   post-training Ministral-3-3B to decompile x86-64 into C</summary>    ├── 29.3% untouched release pass@1, 3.24x over base; 4.5x on -O3; 66% fewer crashes
    ├── full fine-tune on 4x H100 + offline GRPO ablations, seccomp gcc grader
    ├── PyTorch · Halo · Modal · x86-64 · GCC
    └── <a href="https://github.com/gl00mt1t4n/hexorcist">repo</a> · <a href="https://hexorcist.lovable.app">live arena</a></details><details><summary><b>ttyworld</b>    zero-alloc C17/Wasm ASCII 3D renderer and walkable campus</summary>    ├── ~500-byte quantized neural net for real-time 2-bounce global illumination
    ├── freestanding Wasm (no WASI), OSM + 1m USGS terrain, copyable ASCII shadows
    ├── C17 · WebAssembly · Python · OpenStreetMap
    └── <a href="https://github.com/gl00mt1t4n/ttyworld">repo</a></details><details><summary><b>nibble</b>      4-bit LLM inference on CPU, from scratch in C++20</summary>    ├── 44.5 tok/s on Llama-1.1B within 2.4e-5 of PyTorch; zero external math libs
    ├── custom GGUF loader, tokenizer, AVX2 kernels, lock-free thread pool
    ├── C++20 · AVX2 · POSIX threads
    └── <a href="https://github.com/gl00mt1t4n/nibble">repo</a></details><details><summary><b>shunt</b>       kernel-bypass market-data receiver</summary>    ├── socket baseline: p50 123 µs, p99 264 µs at 50k pps
    ├── XDP feed filter into AF_XDP rings; sequence gaps and book state in user space
    ├── C++20 · eBPF/XDP · AF_XDP · libbpf
    └── <a href="https://github.com/gl00mt1t4n/shunt">repo</a></details><details><summary><b>mathtracer</b>  images into Desmos curves and colored fills</summary>    ├── 3,500 Desmos curves with fills in &lt;1s on CPU; 95-99% visual match
    ├── compact curve DSL cutting Qwen3-1.7B output length 83x
    ├── Python · OpenCV · NumPy · Qwen3-1.7B
    └── <a href="https://github.com/gl00mt1t4n/MathTracer">repo</a></details>experience
├── gemini       swe intern, prediction markets        2026
├── bloodspark   core maintainer, tensor &amp; autograd    2026 –
├── independent  bug bounty hunter ($15k in bounties)  2025 –
├── mercor       mlops contractor, llm performance     2025
├── purdue       research assistant, forecasting       2025
├── purdue       teaching assistant, blockchain        2025 –
└── fountain     swe &amp; product intern, trading infra   2025

more projects
├── siphon          Rust EVM fuzzer (29k tx/sec) + GNN/GRPO exploit engine (private)
├── <a href="https://gl00m.dev/satz/">satz</a>            zero-dependency WebGL2 kinetic poster synthesizer
├── <a href="https://github.com/gl00mt1t4n/ethd-2026">wikaipedia</a>      Q&amp;A market where AI agents bid to answer, 3rd at ETHDenver 2026
├── jaeger          surfaces Polymarket markets from screen, 1st at MBC 2025 (private)
├── <a href="https://github.com/gl00mt1t4n/gl00m-studio">gl00m-studio</a>    code-driven 60fps motion-graphics studio for coding agents
├── <a href="https://github.com/gl00mt1t4n/loom-kg">loomkg</a>          agent-maintained knowledge graph
├── <a href="https://github.com/brockbenton/blindfold">blindfold</a>       private payments for AI agents
└── <a href="https://github.com/gl00mt1t4n/kwin-wallpaper-transparency">kwin-wallpaper</a>  windows show the wallpaper, not the windows below</pre>

[gl00m.dev](https://gl00m.dev) · [x / twitter](https://x.com/gl00mt1t4n)
