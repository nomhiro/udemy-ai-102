import os
import json
from azure.ai.vision.imageanalysis import ImageAnalysisClient
from azure.ai.vision.imageanalysis.models import VisualFeatures
from azure.core.credentials import AzureKeyCredential
from dotenv import load_dotenv

# .env ファイルを読み込む
load_dotenv()

# 環境変数からエンドポイントとキーを取得
endpoint = os.getenv("VISION_ENDPOINT")
key = os.getenv("VISION_KEY")

# 画像解析クライアントの初期化
client = ImageAnalysisClient(
    endpoint=endpoint,
    credential=AzureKeyCredential(key)
)

# 画像解析の実行
result = client.analyze(
    image_data=open("./image-001.png", "rb"),
    visual_features=[VisualFeatures.READ]
)

# Json形式で結果を表示
print("result: ", json.dumps(result.as_dict(), indent=4, ensure_ascii=False))

# Jsonをファイルに保存
with open("result.json", "w") as f:
    json.dump(result.as_dict(), f, indent=4, ensure_ascii=False)