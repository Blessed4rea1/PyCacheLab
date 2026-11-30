def sequential_workload(size, block_size=16):
    return [i * block_size for i in range(size)]


def repeated_workload(size, working_set_size, block_size=16):
    if working_set_size <= 0:
        raise ValueError("Working set size must be positive")

    return [
        (i % working_set_size) * block_size
        for i in range(size)
    ]


def conflict_workload(
    size,
    total_lines,
    block_size=16,
    competing_blocks=4
):
    if total_lines <= 0:
        raise ValueError("Total cache lines must be positive")

    if block_size <= 0:
        raise ValueError("Block size must be positive")

    if competing_blocks <= 0:
        raise ValueError("Competing blocks must be positive")

    return [
        (i % competing_blocks) * total_lines * block_size
        for i in range(size)
    ]
