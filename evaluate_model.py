import tensorflow as tf

# ============================================
# Configuration
# ============================================

MODEL_PATH = "models/model.keras"
TEST_DATASET = "dataset/chest_xray/test"

IMG_SIZE = (224, 224)
BATCH_SIZE = 32

# ============================================
# Load Test Dataset
# ============================================

test_dataset = tf.keras.preprocessing.image_dataset_from_directory(
    TEST_DATASET,
    image_size=IMG_SIZE,
    batch_size=BATCH_SIZE,
    shuffle=False,
)

class_names = test_dataset.class_names

AUTOTUNE = tf.data.AUTOTUNE
test_dataset = test_dataset.prefetch(AUTOTUNE)

print("\nClasses:", class_names)

# ============================================
# Load Model
# ============================================

model = tf.keras.models.load_model(MODEL_PATH)

# ============================================
# Evaluate
# ============================================

loss, accuracy = model.evaluate(test_dataset)

print("\n==============================")
print(f"Test Accuracy : {accuracy*100:.2f}%")
print(f"Test Loss     : {loss:.4f}")
print("==============================")