import tensorflow as tf
import numpy as np
import cv2

IMG_SIZE = (224, 224)


def generate_gradcam(model, img_array):
    """
    Generate Grad-CAM heatmap for EfficientNetB0 binary classifier.
    """

    # Get EfficientNet backbone
    base_model = model.get_layer("efficientnetb0")

    # Create feature extractor up to last conv layer
    feature_extractor = tf.keras.Model(
        inputs=base_model.input,
        outputs=base_model.get_layer("top_conv").output
    )

    # Extract classifier layers
    gap_layer = model.get_layer("global_average_pooling2d")
    dropout_layer = model.get_layer("dropout")
    dense_layer = model.get_layer("dense")

    with tf.GradientTape() as tape:

        # Forward pass through EfficientNet
        conv_outputs = feature_extractor(img_array)

        tape.watch(conv_outputs)

        # Forward pass through classifier head
        x = gap_layer(conv_outputs)
        x = dropout_layer(x, training=False)
        predictions = dense_layer(x)

        # Binary classifier output
        loss = predictions[:, 0]

    # Compute gradients
    grads = tape.gradient(loss, conv_outputs)

    # Global Average Pooling over gradients
    pooled_grads = tf.reduce_mean(grads, axis=(0, 1, 2))

    conv_outputs = conv_outputs[0]

    # Weighted combination
    heatmap = tf.reduce_sum(
        conv_outputs * pooled_grads,
        axis=-1
    )

    # ReLU
    heatmap = tf.maximum(heatmap, 0)

    # Normalize
    heatmap = heatmap / (tf.reduce_max(heatmap) + 1e-8)

    return heatmap.numpy()


def overlay_heatmap(original_img, heatmap):
    """
    Overlay Grad-CAM heatmap on original image.
    """

    heatmap = cv2.resize(
        heatmap,
        (original_img.shape[1], original_img.shape[0])
    )

    heatmap = np.uint8(255 * heatmap)

    heatmap = cv2.applyColorMap(
        heatmap,
        cv2.COLORMAP_JET
    )

    overlay = cv2.addWeighted(
        original_img,
        0.6,
        heatmap,
        0.4,
        0
    )

    return overlay