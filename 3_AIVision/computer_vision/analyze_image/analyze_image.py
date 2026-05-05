import os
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
    visual_features=[VisualFeatures.CAPTION, VisualFeatures.READ],
    gender_neutral_caption=True,
    language="en",
)

# Json形式で結果を表示
print("result: ", result.as_dict())