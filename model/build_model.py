
from pathlib import Path
import numpy as np
import onnx
from onnx import helper, TensorProto, numpy_helper

output_path = Path(__file__).parent / "sentiment.onnx"

weights = np.array([
    [1.0, 0.0],
    [0.0, 1.0]
], dtype=np.float32)

bias = np.array([0.0, 0.0], dtype=np.float32)

graph = helper.make_graph(
    nodes=[
        helper.make_node(
            "MatMul",
            ["features", "weights"],
            ["scores"]
        ),
        helper.make_node(
            "Add",
            ["scores", "bias"],
            ["logits"]
        )
    ],
    name="SentimentModel",
    inputs=[
        helper.make_tensor_value_info(
            "features", TensorProto.FLOAT, ["batch", 2]
        )
    ],
    outputs=[
        helper.make_tensor_value_info(
            "logits", TensorProto.FLOAT, ["batch", 2]
        )
    ],
    initializer=[
        numpy_helper.from_array(weights, name="weights"),
        numpy_helper.from_array(bias, name="bias")
    ]
)

model = helper.make_model(
    graph,
    producer_name="advanced-ml-cd",
    opset_imports=[helper.make_opsetid("", 17)]
)

model.ir_version = 9

onnx.checker.check_model(model)
onnx.save(model, output_path)

print("ONNX model created successfully!")
