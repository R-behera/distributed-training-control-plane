    # Upstream Review: meta-pytorch/monarch

    ## Why this source matters

    PyTorch Single Controller

    ## Open issues sampled

    - #3528: [Add flame graph support for distributed telemetry (from the admin API).](https://github.com/meta-pytorch/monarch/issues/3528)
- #3437: [PySpan is unsendable panic when async endpoints cross await boundaries](https://github.com/meta-pytorch/monarch/issues/3437)
- #3435: [call() blocks indefinitely when a child process in the mesh is killed](https://github.com/meta-pytorch/monarch/issues/3435)

    ## Open pull requests sampled

    - #3616: [[hyperactor_mesh] replace Name with mesh id types throughout](https://github.com/meta-pytorch/monarch/pull/3616)
- #3615: [[hyperactor_mesh] add ResourceId and mesh id types](https://github.com/meta-pytorch/monarch/pull/3615)
- #3614: [[hyperactor] switch reference:: Display/FromStr to underlying ref_:: format](https://github.com/meta-pytorch/monarch/pull/3614)

    ## Derivative angle

    Distributed Training Control Plane exists to close the productization gap around this upstream by centering a real operator, a concrete workflow, and a deployable application surface.
