import React, {useEffect, useState} from "react";
import ReactFlow, {
  Background,
  Controls,
  useReactFlow
} from "reactflow";

import "reactflow/dist/style.css";


function computeNodeLayers(nodes, edges) {
  const layerMap = {};

  nodes.forEach((n) => {
    layerMap[n.id] = 0;
  });

  edges.forEach((e) => {
    const sourceLayer = layerMap[e.from_node] ?? 0;
    const targetLayer = layerMap[e.to_node] ?? 0;

    if (targetLayer <= sourceLayer) {
      layerMap[e.to_node] = sourceLayer + 1;
    }
  });

  return layerMap;
}

function AutoFitView() {
  const { fitView } = useReactFlow();

  useEffect(() => {
    setTimeout(() => {
      fitView({ padding: 0.3 });
    }, 50);
  }, [fitView]);

  return null;
}

export default function AIArchitectureDiagram({ architecture }) {
  const [selectedNode, setSelectedNode] = useState(null);
  if (!architecture) return null;

  const layerSpacingX = 260;
  const startOffsetX = 120;
  const layerSpacingY = 120;

  const layerMap = computeNodeLayers(
    architecture.nodes,
    architecture.edges
  );


  const nodes = architecture.nodes.map((n, index) => {

    const layer = layerMap[n.id] ?? 0;

    return {
      id: n.id,

      data: {
        label: (
          <div
            onClick={() => setSelectedNode(n)}
            style={{
            padding: "10px 14px",
            fontSize: "12px",
            fontWeight: 600,
            color: "#fff",
            background:
                selectedNode?.id === n.id
                ? "linear-gradient(135deg,#2563eb,#1e40af)"
                : "linear-gradient(135deg,#1e293b,#0f172a)",
            border:
                selectedNode?.id === n.id
                ? "2px solid #60a5fa"
                : "1px solid #3b82f6",
            borderRadius: "10px",
            minWidth: "150px",
            textAlign: "center",
            boxShadow: "0 8px 25px rgba(59,130,246,0.35)"
                }}
           >
            {n.label}
          </div>
        )
      },

      position: {
        x: startOffsetX + layer * layerSpacingX,
        y: index * layerSpacingY
      },

      type: "default"
    };

  });

const edges = architecture.edges.map((e, i) => {

  const isConnected =
    selectedNode &&
    (e.from_node === selectedNode.id ||
      e.to_node === selectedNode.id);

  return {
    id: `e-${i}`,
    source: e.from_node,
    target: e.to_node,
    animated: true,

    style: {
      stroke: isConnected ? "#2563eb" : "#60a5fa",
      strokeWidth: isConnected ? 4 : 2,
      opacity: isConnected ? 1 : 0.5
    }
  };
});


  return (
    <div
      style={{
        width: "100%",
        height: "520px",
        borderRadius: "12px"
      }}
    >

      <ReactFlow
        nodes={nodes}
        edges={edges}
        defaultEdgeOptions={{ animated: true }}
        onPaneClick={() => setSelectedNode(null)}
      >
      {selectedNode && (
  <div
    style={{
      position: "absolute",
      right: "20px",
      top: "20px",
      width: "280px",
      background: "#0f172a",
      border: "1px solid #3b82f6",
      borderRadius: "10px",
      padding: "16px",
      color: "#e5e7eb",
      boxShadow: "0 10px 30px rgba(0,0,0,0.4)",
      pointerEvents: "auto",
      zIndex: 10
    }}
  >
    <h4 style={{ marginBottom: "8px" }}>
      {selectedNode.label}
    </h4>

    <p style={{ fontSize: "13px", opacity: 0.85 }}>
      {selectedNode.description || "No description available."}
    </p>

    <button
      onClick={() => setSelectedNode(null)}
      style={{
        marginTop: "10px",
        padding: "6px 10px",
        borderRadius: "6px",
        border: "none",
        background: "#3b82f6",
        color: "white",
        cursor: "pointer"
      }}
    >
      Close
    </button>
  </div>
)}
        <AutoFitView />
        <Background />
        <Controls />
      </ReactFlow>

    </div>
  );

}