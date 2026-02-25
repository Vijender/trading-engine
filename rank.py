from backend.data.data_yahoo import get_snapshot_from_yahoo, compute_iv_rank



rank = compute_iv_rank("MU")
print(f"rank - {rank}")