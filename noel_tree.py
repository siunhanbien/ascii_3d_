import numpy as np
def create_pine_tree(
    tiers: int = 5,
    points_per_tier: int = 1200,
    trunk_points: int = 800,
    base_radius: float = 3.0,
    height: float = 7.0,
    seed: int = 42,
    dtype=np.float32,
) -> np.ndarray:
  """Tạo đám mây điểm cây thông 3D dạng (N, 4): [x, y, z, 1.0].

  Trục y hướng lên trên (đỉnh cây ở y cao nhất, gốc ở y thấp nhất).
  """
  rng = np.random.default_rng(seed)
  parts = []
  type = []
  label_parts= []
  trunk_height = height * 0.18
  foliage_height = height - trunk_height
  tier_h = foliage_height / tiers

  # 1. Các tầng tán lá (hình nón cụt/nón xoay quanh trục y)
  for i in range(tiers):
    # Tầng dưới rộng hơn, tầng trên thu nhỏ dần
    scale_r = 1.0 - 0.72 * (i / max(tiers - 1, 1))
    r_max = base_radius * scale_r

    # Lấy mẫu chiều cao t trong tầng [0, 1] -> bán kính giảm dần lên đỉnh tầng
    t = rng.random(points_per_tier)
    y_local = t * tier_h
    r = r_max * (1.0 - t)

    # Góc quanh trục y và độ lồi/nhám nhẹ để có chiều sâu 3D
    theta = rng.uniform(0.0, 2.0 * np.pi, points_per_tier)
    # Có thể dùng r * rng.uniform(0.75, 1.0, ...) nếu muốn cả phần ruột bên trong
    x = r * np.cos(theta)
    z = r * np.sin(theta)
    y = trunk_height + i * (tier_h * 0.72) + y_local

    tier_pts = np.column_stack([x, y, z, np.ones(points_per_tier)])
    label_parts.append(np.full(points_per_tier, "00", dtype="<U4"))
    parts.append(tier_pts)

  # 2. Thân cây (hình trụ quanh trục y từ y=0 đến trunk_height)
  trunk_r = base_radius * 0.14
  y_trunk = rng.uniform(0.0, trunk_height, trunk_points)
  theta_t = rng.uniform(0.0, 2.0 * np.pi, trunk_points)
  r_t = trunk_r * np.sqrt(rng.random(trunk_points))

  x_trunk = r_t * np.cos(theta_t)
  z_trunk = r_t * np.sin(theta_t)
  trunk_pts = np.column_stack([x_trunk, y_trunk, z_trunk, np.ones(trunk_points)])
  label_parts.append(np.full(trunk_points, "log", dtype="<U4"))
  parts.append(trunk_pts)

  labels = np.concatenate(label_parts)
  tree = np.vstack(parts).astype(dtype)
  return tree ,label
