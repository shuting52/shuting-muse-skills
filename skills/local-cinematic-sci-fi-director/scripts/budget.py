import argparse
from decimal import Decimal

parser = argparse.ArgumentParser(
    description="Calculate estimated production budget."
)

parser.add_argument(
    "--image-price",
    type=Decimal,
    required=True
)
parser.add_argument(
    "--video-price",
    type=Decimal,
    required=True,
    help="Price per billed video second"
)
parser.add_argument(
    "--seconds",
    type=int,
    default=5
)
parser.add_argument(
    "--films",
    type=int,
    default=3
)
parser.add_argument(
    "--unit",
    default="credits"
)

a = parser.parse_args()

if (
    a.image_price < 0
    or a.video_price < 0
    or a.seconds <= 0
    or a.films <= 0
):
    parser.error("Invalid price or quantity.")

plans = {
    "首轮预算": (14, 10),
    "推荐预算": (21, 14),
    "理论上限": (42, 30)
}

for name, (images, clips) in plans.items():
    images *= a.films
    clips *= a.films
    seconds = clips * a.seconds

    cost = (
        images * a.image_price
        + seconds * a.video_price
    )

    print(
        f"{name}: 图片{images}张, "
        f"视频{seconds}秒, "
        f"预计费用{cost} {a.unit}"
    )

print("以上为估算，不代表实际消费或预算授权。")
