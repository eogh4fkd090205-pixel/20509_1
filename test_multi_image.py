from keras.models import load_model  # TensorFlow is required for Keras to work
from PIL import Image, ImageOps  # Install pillow instead of PIL
import numpy as np #수학과 관련된 라이브러리를 np라고 부르자
import os  
import cv2    #운영체제와 관련된 라이브러리
import glob

#소스와 같은 경로로 설정하기
os.chdir(os.path.dirname(os.path.abspath(os.path.abspath(__file__))))


#숫자의 과학적 표기를 (e32...)안한다(0.373782 방식으로 보낸다)
# Disable scientific notation for clarity
np.set_printoptions(suppress=True)

# Load the model 케라스 모델 업로드
model = load_model("keras_Model.h5", compile=False)

# Load the labels 레이블을 읽기모드로 줄단위로 읽어온다
class_names = open("labels.txt", "r").readlines()

#shape=(1,224,224,3)그림하나를 224*224 사이즈,3(rgb)
#배열형태로 저장할수있는 공간을 만든다.
data = np.ndarray(shape=(1, 224, 224, 3), dtype=np.float32)

#특정 폴더에 저장된 이미지를 모두 읽어오자
#이미지 확장자만 찾자
valid_extension = ('jpg','png')
image_files = []

for f in glob.glob("imgs\\*") :
    if f.lower().endswith(valid_extension):
        image_files.append(f)
if not image_files:
    print("파일이 없습니다.")
    exit()

#반복작업
for file_name in image_files:


    # 이미지를 읽어와서 RGB형태로 바꾸다.
    image = Image.open(file_name).convert("RGB")


    # 읽은 이미지를 224*224 사이즈로 FIT(맞춘다.)
    size = (224, 224)
    image = ImageOps.fit(image, size, Image.Resampling.LANCZOS)

    # 이미지를 넘파이에서 계산하는 단위의 배열형태로 바꾼다.
    image_array = np.asarray(image)

    #이미지를 정규화한다.
    normalized_image_array = (image_array.astype(np.float32) / 127.5) - 1

    # 정규화된 이미지 배열을 미리 만들어둔 공간(data)에 저장한다.
    data[0] = normalized_image_array

    #지금까지 한 모든 단계가 "전처리"관계

    # 지금부터는 예측하는 단계
    prediction = model.predict(data) #0 76%,1 21%,2 5 %
    index = np.argmax(prediction) #가장 최대값 0 76
    class_name = class_names[index]#0 Scissors
    confidence_score = prediction[0][index] #76%

    # Print prediction and confidence score
    print("Class:", class_name[2:], end="")
    print("Confidence Score:", confidence_score)

    #OpenCV를 활용하여 화면에 표시하기
    display_image = cv2.cvtColor(np.array(image),cv2.COLOR_RGB2BGR)
    cv2.putText(display_image,class_name[2:], (0,0),cv2.FONT_HERSHEY_SIMPLEX,1,(123,0,0),2,cv2.LINE_AA)
    cv2.imshow("Image",display_image)
    key = cv2.waitKey(0)
    print(key)
    if key==ord('q'): 
       break
    
cv2.destroyAllWindows()
