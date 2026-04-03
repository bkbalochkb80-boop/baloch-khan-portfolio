import { useRef, useMemo, useEffect, useState, useCallback } from "react";
import { Canvas, useFrame, useThree } from "@react-three/fiber";
import { Float, MeshDistortMaterial, MeshWobbleMaterial, Edges } from "@react-three/drei";
import * as THREE from "three";

/* ── Global mouse tracker (normalized -1 to 1) ── */
const mouseState = { x: 0, y: 0 };

const MouseTracker = () => {
  const { viewport } = useThree();
  useEffect(() => {
    const onMove = (e: MouseEvent) => {
      mouseState.x = (e.clientX / window.innerWidth) * 2 - 1;
      mouseState.y = -(e.clientY / window.innerHeight) * 2 + 1;
    };
    window.addEventListener("mousemove", onMove);
    return () => window.removeEventListener("mousemove", onMove);
  }, []);
  return null;
};

/* ── Cursor-reactive wrapper: objects drift toward/away from cursor ── */
const CursorReactive = ({
  children,
  position,
  attractStrength = 0.8,
  repel = false,
}: {
  children: React.ReactNode;
  position: [number, number, number];
  attractStrength?: number;
  repel?: boolean;
}) => {
  const ref = useRef<THREE.Group>(null!);
  const { viewport } = useThree();

  useFrame(() => {
    const mx = mouseState.x * (viewport.width / 2);
    const my = mouseState.y * (viewport.height / 2);
    const dx = mx - position[0];
    const dy = my - position[1];
    const dist = Math.sqrt(dx * dx + dy * dy);
    const maxDist = 5;

    if (dist < maxDist) {
      const force = (1 - dist / maxDist) * attractStrength;
      const dir = repel ? -1 : 1;
      ref.current.position.x = position[0] + dx * force * 0.15 * dir;
      ref.current.position.y = position[1] + dy * force * 0.15 * dir;
      const s = 1 + (1 - dist / maxDist) * 0.2;
      ref.current.scale.setScalar(s);
    } else {
      ref.current.position.x += (position[0] - ref.current.position.x) * 0.05;
      ref.current.position.y += (position[1] - ref.current.position.y) * 0.05;
      ref.current.scale.lerp(new THREE.Vector3(1, 1, 1), 0.05);
    }
  });

  return (
    <group ref={ref} position={position}>
      {children}
    </group>
  );
};

/* ── Code bracket </> ── */
const CodeBracket = ({ position, color }: { position: [number, number, number]; color: string }) => {
  const ref = useRef<THREE.Group>(null!);
  const speed = useMemo(() => Math.random() * 0.3 + 0.1, []);
  useFrame((_, delta) => {
    ref.current.rotation.y += delta * speed;
    ref.current.rotation.x += delta * speed * 0.5;
  });
  return (
    <CursorReactive position={position} repel>
      <Float speed={2} rotationIntensity={1.5} floatIntensity={1.5}>
        <group ref={ref} scale={0.35}>
          <mesh position={[-0.4, 0, 0]}><boxGeometry args={[0.08, 1, 0.08]} /><meshStandardMaterial color={color} metalness={0.8} roughness={0.2} /></mesh>
          <mesh position={[-0.55, 0.46, 0]} rotation={[0, 0, Math.PI / 4]}><boxGeometry args={[0.08, 0.3, 0.08]} /><meshStandardMaterial color={color} metalness={0.8} roughness={0.2} /></mesh>
          <mesh position={[-0.55, -0.46, 0]} rotation={[0, 0, -Math.PI / 4]}><boxGeometry args={[0.08, 0.3, 0.08]} /><meshStandardMaterial color={color} metalness={0.8} roughness={0.2} /></mesh>
          <mesh position={[0.4, 0, 0]}><boxGeometry args={[0.08, 1, 0.08]} /><meshStandardMaterial color={color} metalness={0.8} roughness={0.2} /></mesh>
          <mesh position={[0.55, 0.46, 0]} rotation={[0, 0, -Math.PI / 4]}><boxGeometry args={[0.08, 0.3, 0.08]} /><meshStandardMaterial color={color} metalness={0.8} roughness={0.2} /></mesh>
          <mesh position={[0.55, -0.46, 0]} rotation={[0, 0, Math.PI / 4]}><boxGeometry args={[0.08, 0.3, 0.08]} /><meshStandardMaterial color={color} metalness={0.8} roughness={0.2} /></mesh>
          <mesh rotation={[0, 0, -0.3]}><boxGeometry args={[0.06, 0.9, 0.06]} /><meshStandardMaterial color={color} metalness={0.8} roughness={0.2} /></mesh>
        </group>
      </Float>
    </CursorReactive>
  );
};

/* ── Wireframe icosahedron ── */
const NeuralNode = ({ position, scale = 0.5 }: { position: [number, number, number]; scale?: number }) => {
  const ref = useRef<THREE.Mesh>(null!);
  useFrame((_, delta) => { ref.current.rotation.x += delta * 0.15; ref.current.rotation.z += delta * 0.1; });
  return (
    <CursorReactive position={position} attractStrength={1.2}>
      <Float speed={1.5} rotationIntensity={2} floatIntensity={2}>
        <mesh ref={ref} scale={scale}><icosahedronGeometry args={[1, 1]} /><meshStandardMaterial color="#C9A84C" wireframe transparent opacity={0.35} /></mesh>
      </Float>
    </CursorReactive>
  );
};

/* ── Distorted data blob ── */
const DataBlob = ({ position, color = "#2D5A3D", scale = 0.4 }: { position: [number, number, number]; color?: string; scale?: number }) => (
  <CursorReactive position={position} repel attractStrength={0.6}>
    <Float speed={2.5} rotationIntensity={1} floatIntensity={1.8}>
      <mesh scale={scale}><sphereGeometry args={[1, 32, 32]} /><MeshDistortMaterial color={color} distort={0.4} speed={2} transparent opacity={0.5} metalness={0.9} roughness={0.1} /></mesh>
    </Float>
  </CursorReactive>
);

/* ── Gear ── */
const GearShape = ({ position, scale = 0.3 }: { position: [number, number, number]; scale?: number }) => {
  const ref = useRef<THREE.Mesh>(null!);
  useFrame((_, delta) => { ref.current.rotation.z += delta * 0.3; });
  return (
    <CursorReactive position={position} attractStrength={0.9}>
      <Float speed={1.8} rotationIntensity={0.5} floatIntensity={1.2}>
        <mesh ref={ref} scale={scale}><torusGeometry args={[1, 0.15, 8, 6]} /><meshStandardMaterial color="#C9A84C" metalness={0.9} roughness={0.1} transparent opacity={0.4} /><Edges threshold={15} color="#C9A84C" /></mesh>
      </Float>
    </CursorReactive>
  );
};

/* ── Chip / PCB ── */
const Chip = ({ position }: { position: [number, number, number] }) => {
  const ref = useRef<THREE.Group>(null!);
  useFrame((_, delta) => { ref.current.rotation.y += delta * 0.2; });
  return (
    <CursorReactive position={position} repel attractStrength={0.7}>
      <Float speed={1.2} rotationIntensity={1} floatIntensity={1.5}>
        <group ref={ref} scale={0.3}>
          <mesh><boxGeometry args={[1.2, 0.1, 1.2]} /><meshStandardMaterial color="#1a3a25" metalness={0.7} roughness={0.3} /></mesh>
          {[-0.4, 0, 0.4].map((x) => [-0.7, 0.7].map((z) => (
            <mesh key={`p${x}-${z}`} position={[x, 0, z]}><boxGeometry args={[0.08, 0.05, 0.15]} /><meshStandardMaterial color="#C9A84C" metalness={1} roughness={0} /></mesh>
          )))}
          {[-0.7, 0.7].map((x) => [-0.4, 0, 0.4].map((z) => (
            <mesh key={`q${x}-${z}`} position={[x, 0, z]}><boxGeometry args={[0.15, 0.05, 0.08]} /><meshStandardMaterial color="#C9A84C" metalness={1} roughness={0} /></mesh>
          )))}
          <mesh position={[0, 0.08, 0]}><boxGeometry args={[0.5, 0.06, 0.5]} /><meshStandardMaterial color="#C9A84C" metalness={0.9} roughness={0.1} transparent opacity={0.6} /></mesh>
        </group>
      </Float>
    </CursorReactive>
  );
};

/* ── Wobble loading ring ── */
const LoadingRing = ({ position }: { position: [number, number, number] }) => {
  const ref = useRef<THREE.Mesh>(null!);
  useFrame((_, delta) => { ref.current.rotation.x += delta * 0.4; ref.current.rotation.y += delta * 0.2; });
  return (
    <CursorReactive position={position} attractStrength={1}>
      <Float speed={3} rotationIntensity={2} floatIntensity={1}>
        <mesh ref={ref} scale={0.35}><torusGeometry args={[1, 0.2, 16, 32]} /><MeshWobbleMaterial color="#C9A84C" factor={0.3} speed={2} transparent opacity={0.3} metalness={0.8} roughness={0.2} /></mesh>
      </Float>
    </CursorReactive>
  );
};

/* ── Terminal cursor ── */
const TerminalCursor = ({ position }: { position: [number, number, number] }) => {
  const ref = useRef<THREE.Mesh>(null!);
  useFrame(({ clock }) => { ref.current.visible = Math.sin(clock.getElapsedTime() * 4) > 0; ref.current.rotation.y = clock.getElapsedTime() * 0.3; });
  return (
    <CursorReactive position={position} repel attractStrength={1.5}>
      <Float speed={2} rotationIntensity={0.5} floatIntensity={2}>
        <mesh ref={ref} scale={0.25}><boxGeometry args={[0.5, 1, 0.1]} /><meshStandardMaterial color="#C9A84C" emissive="#C9A84C" emissiveIntensity={0.5} transparent opacity={0.5} /></mesh>
      </Float>
    </CursorReactive>
  );
};

/* ── DNA Helix ── */
const DNAHelix = ({ position }: { position: [number, number, number] }) => {
  const ref = useRef<THREE.Group>(null!);
  useFrame(({ clock }) => { ref.current.rotation.y = clock.getElapsedTime() * 0.5; });
  const points = useMemo(() => {
    const arr: [number, number, number, number, number, number][] = [];
    for (let i = 0; i < 12; i++) {
      const t = (i / 12) * Math.PI * 4;
      const y = (i / 12) * 2 - 1;
      arr.push([Math.cos(t) * 0.3, y, Math.sin(t) * 0.3, Math.cos(t + Math.PI) * 0.3, y, Math.sin(t + Math.PI) * 0.3]);
    }
    return arr;
  }, []);
  return (
    <CursorReactive position={position} attractStrength={1}>
      <Float speed={1.5} rotationIntensity={1} floatIntensity={1.5}>
        <group ref={ref} scale={0.6}>
          {points.map((p, i) => (
            <group key={i}>
              <mesh position={[p[0], p[1], p[2]]}><sphereGeometry args={[0.06, 8, 8]} /><meshStandardMaterial color="#C9A84C" metalness={0.9} roughness={0.1} emissive="#C9A84C" emissiveIntensity={0.3} /></mesh>
              <mesh position={[p[3], p[4], p[5]]}><sphereGeometry args={[0.06, 8, 8]} /><meshStandardMaterial color="#2D5A3D" metalness={0.9} roughness={0.1} emissive="#2D5A3D" emissiveIntensity={0.3} /></mesh>
              <mesh position={[(p[0]+p[3])/2, p[1], (p[2]+p[5])/2]} rotation={[0, 0, Math.atan2(p[5]-p[2], p[3]-p[0])]}><boxGeometry args={[0.6, 0.02, 0.02]} /><meshStandardMaterial color="#C9A84C" transparent opacity={0.3} /></mesh>
            </group>
          ))}
        </group>
      </Float>
    </CursorReactive>
  );
};

/* ── Atom model ── */
const AtomModel = ({ position }: { position: [number, number, number] }) => {
  const ref1 = useRef<THREE.Mesh>(null!);
  const ref2 = useRef<THREE.Mesh>(null!);
  const ref3 = useRef<THREE.Mesh>(null!);
  useFrame(({ clock }) => {
    const t = clock.getElapsedTime();
    ref1.current.rotation.z = t * 0.8;
    ref2.current.rotation.z = t * 0.6;
    ref3.current.rotation.z = t * 0.4;
  });
  return (
    <CursorReactive position={position} attractStrength={1.3}>
      <Float speed={2} rotationIntensity={1} floatIntensity={1.5}>
        <group scale={0.3}>
          <mesh><sphereGeometry args={[0.15, 16, 16]} /><meshStandardMaterial color="#C9A84C" emissive="#C9A84C" emissiveIntensity={0.8} /></mesh>
          <mesh ref={ref1} rotation={[0, 0, 0]}><torusGeometry args={[0.8, 0.02, 8, 64]} /><meshStandardMaterial color="#C9A84C" transparent opacity={0.4} /></mesh>
          <mesh ref={ref2} rotation={[Math.PI / 3, 0, 0]}><torusGeometry args={[0.8, 0.02, 8, 64]} /><meshStandardMaterial color="#2D5A3D" transparent opacity={0.4} /></mesh>
          <mesh ref={ref3} rotation={[-Math.PI / 3, 0, 0]}><torusGeometry args={[0.8, 0.02, 8, 64]} /><meshStandardMaterial color="#C9A84C" transparent opacity={0.3} /></mesh>
        </group>
      </Float>
    </CursorReactive>
  );
};

/* ── Glowing cube matrix ── */
const CubeMatrix = ({ position }: { position: [number, number, number] }) => {
  const ref = useRef<THREE.Group>(null!);
  useFrame((_, delta) => { ref.current.rotation.x += delta * 0.2; ref.current.rotation.y += delta * 0.15; });
  return (
    <CursorReactive position={position} repel attractStrength={0.8}>
      <Float speed={1.5} rotationIntensity={1.5} floatIntensity={1}>
        <group ref={ref} scale={0.2}>
          {[-1, 0, 1].map(x => [-1, 0, 1].map(y => [-1, 0, 1].map(z => {
            const isCenter = x === 0 && y === 0 && z === 0;
            return (
              <mesh key={`${x}${y}${z}`} position={[x * 0.6, y * 0.6, z * 0.6]}>
                <boxGeometry args={[0.3, 0.3, 0.3]} />
                <meshStandardMaterial
                  color={isCenter ? "#C9A84C" : "#2D5A3D"}
                  transparent opacity={isCenter ? 0.8 : 0.2}
                  metalness={0.9} roughness={0.1}
                  emissive={isCenter ? "#C9A84C" : "#000"}
                  emissiveIntensity={isCenter ? 0.5 : 0}
                />
              </mesh>
            );
          })))}
        </group>
      </Float>
    </CursorReactive>
  );
};

/* ── Wireframe diamond ── */
const Diamond = ({ position }: { position: [number, number, number] }) => {
  const ref = useRef<THREE.Mesh>(null!);
  useFrame((_, delta) => { ref.current.rotation.y += delta * 0.4; });
  return (
    <CursorReactive position={position} attractStrength={1.1}>
      <Float speed={2} rotationIntensity={1.5} floatIntensity={1.5}>
        <mesh ref={ref} scale={0.35}><octahedronGeometry args={[1, 0]} /><meshStandardMaterial color="#C9A84C" wireframe transparent opacity={0.4} /><Edges threshold={15} color="#C9A84C" /></mesh>
      </Float>
    </CursorReactive>
  );
};

/* ── Floating code hash # ── */
const HashSymbol = ({ position }: { position: [number, number, number] }) => {
  const ref = useRef<THREE.Group>(null!);
  useFrame((_, delta) => { ref.current.rotation.z += delta * 0.2; ref.current.rotation.y += delta * 0.1; });
  return (
    <CursorReactive position={position} repel attractStrength={0.9}>
      <Float speed={2.5} rotationIntensity={1} floatIntensity={2}>
        <group ref={ref} scale={0.25}>
          <mesh position={[-0.2, 0, 0]}><boxGeometry args={[0.06, 1, 0.06]} /><meshStandardMaterial color="#C9A84C" metalness={0.8} roughness={0.2} /></mesh>
          <mesh position={[0.2, 0, 0]}><boxGeometry args={[0.06, 1, 0.06]} /><meshStandardMaterial color="#C9A84C" metalness={0.8} roughness={0.2} /></mesh>
          <mesh position={[0, 0.2, 0]} rotation={[0, 0, Math.PI / 2]}><boxGeometry args={[0.06, 0.8, 0.06]} /><meshStandardMaterial color="#C9A84C" metalness={0.8} roughness={0.2} /></mesh>
          <mesh position={[0, -0.2, 0]} rotation={[0, 0, Math.PI / 2]}><boxGeometry args={[0.06, 0.8, 0.06]} /><meshStandardMaterial color="#C9A84C" metalness={0.8} roughness={0.2} /></mesh>
        </group>
      </Float>
    </CursorReactive>
  );
};

/* ── Pulsing ring ── */
const PulseRing = ({ position }: { position: [number, number, number] }) => {
  const ref = useRef<THREE.Mesh>(null!);
  useFrame(({ clock }) => {
    const s = 0.3 + Math.sin(clock.getElapsedTime() * 2) * 0.08;
    ref.current.scale.setScalar(s);
    ref.current.rotation.x = clock.getElapsedTime() * 0.5;
  });
  return (
    <CursorReactive position={position} attractStrength={1.2}>
      <Float speed={1.5} rotationIntensity={0.5} floatIntensity={1}>
        <mesh ref={ref}><torusGeometry args={[1, 0.08, 16, 64]} /><meshStandardMaterial color="#C9A84C" emissive="#C9A84C" emissiveIntensity={0.4} transparent opacity={0.35} /></mesh>
      </Float>
    </CursorReactive>
  );
};

/* ── Tetrahedron ── */
const Tetra = ({ position }: { position: [number, number, number] }) => {
  const ref = useRef<THREE.Mesh>(null!);
  useFrame((_, delta) => { ref.current.rotation.x += delta * 0.3; ref.current.rotation.y += delta * 0.2; });
  return (
    <CursorReactive position={position} repel attractStrength={0.7}>
      <Float speed={2} rotationIntensity={2} floatIntensity={1.5}>
        <mesh ref={ref} scale={0.3}><tetrahedronGeometry args={[1, 0]} /><meshStandardMaterial color="#2D5A3D" wireframe transparent opacity={0.35} /></mesh>
      </Float>
    </CursorReactive>
  );
};

/* ── Orbiting particles ── */
const OrbitParticles = () => {
  const ref = useRef<THREE.Points>(null!);
  const count = 350;
  const positions = useMemo(() => {
    const arr = new Float32Array(count * 3);
    for (let i = 0; i < count; i++) {
      const theta = Math.random() * Math.PI * 2;
      const phi = Math.random() * Math.PI;
      const r = 6 + Math.random() * 6;
      arr[i * 3] = r * Math.sin(phi) * Math.cos(theta);
      arr[i * 3 + 1] = r * Math.sin(phi) * Math.sin(theta);
      arr[i * 3 + 2] = r * Math.cos(phi);
    }
    return arr;
  }, []);

  useFrame((_, delta) => {
    ref.current.rotation.y += delta * 0.02;
    ref.current.rotation.x += delta * 0.01;
  });

  return (
    <points ref={ref}>
      <bufferGeometry><bufferAttribute attach="attributes-position" args={[positions, 3]} /></bufferGeometry>
      <pointsMaterial size={0.04} color="#C9A84C" transparent opacity={0.4} sizeAttenuation />
    </points>
  );
};

/* ── Cursor-following light ── */
const CursorLight = () => {
  const ref = useRef<THREE.PointLight>(null!);
  const { viewport } = useThree();
  useFrame(() => {
    ref.current.position.x = mouseState.x * (viewport.width / 2);
    ref.current.position.y = mouseState.y * (viewport.height / 2);
    ref.current.position.z = 3;
  });
  return <pointLight ref={ref} intensity={0.6} color="#C9A84C" distance={8} />;
};

/* ── Main scene ── */
const Floating3DScene = () => {
  return (
    <div className="fixed inset-0 pointer-events-none z-[2]" aria-hidden="true">
      <Canvas
        camera={{ position: [0, 0, 10], fov: 50 }}
        dpr={[1, 1.5]}
        gl={{ antialias: true, alpha: true }}
        style={{ pointerEvents: "none" }}
      >
        <MouseTracker />
        <ambientLight intensity={0.3} />
        <directionalLight position={[5, 5, 5]} intensity={0.5} color="#C9A84C" />
        <pointLight position={[-5, -3, 3]} intensity={0.3} color="#2D5A3D" />
        <CursorLight />

        {/* Code brackets */}
        <CodeBracket position={[-5, 3, -2]} color="#C9A84C" />
        <CodeBracket position={[5.5, -2.5, -3]} color="#2D5A3D" />
        <CodeBracket position={[3, 4.5, -4]} color="#C9A84C" />

        {/* Neural nodes */}
        <NeuralNode position={[4, 3.5, -1]} />
        <NeuralNode position={[-4.5, -3, -2]} />
        <NeuralNode position={[-6, 2, -3]} scale={0.35} />

        {/* Data blobs */}
        <DataBlob position={[-3, -1.5, -4]} />
        <DataBlob position={[3.5, 1, -3]} />
        <DataBlob position={[6, 3, -5]} color="#C9A84C" scale={0.3} />

        {/* Gears */}
        <GearShape position={[-6, 1, -2]} />
        <GearShape position={[6, -1, -1]} />
        <GearShape position={[-2, 4.5, -3]} scale={0.2} />

        {/* Chips */}
        <Chip position={[0, 4, -3]} />
        <Chip position={[-2, -4, -2]} />
        <Chip position={[5, -4, -4]} />

        {/* Loading rings */}
        <LoadingRing position={[5, 0.5, -4]} />
        <LoadingRing position={[-5.5, -2, -3]} />

        {/* Terminal cursors */}
        <TerminalCursor position={[2, -3.5, -1]} />
        <TerminalCursor position={[-3, 2.5, -2]} />
        <TerminalCursor position={[6.5, 2, -2]} />

        {/* NEW: DNA helix */}
        <DNAHelix position={[-5, 0, -3]} />
        <DNAHelix position={[4, -3, -4]} />

        {/* NEW: Atom models */}
        <AtomModel position={[0, -3, -2]} />
        <AtomModel position={[-3.5, 4, -3]} />
        <AtomModel position={[6, 1.5, -2]} />

        {/* NEW: Cube matrices */}
        <CubeMatrix position={[-6, -4, -3]} />
        <CubeMatrix position={[2, 4.5, -2]} />

        {/* NEW: Diamonds */}
        <Diamond position={[0, 2, -2]} />
        <Diamond position={[-4, -1, -3]} />
        <Diamond position={[5, 4, -3]} />

        {/* NEW: Hash symbols */}
        <HashSymbol position={[-1.5, -3.5, -1]} />
        <HashSymbol position={[4.5, -1.5, -2]} />
        <HashSymbol position={[-6.5, 3.5, -2]} />

        {/* NEW: Pulse rings */}
        <PulseRing position={[1, 3, -3]} />
        <PulseRing position={[-4, -4.5, -2]} />
        <PulseRing position={[6.5, -3, -3]} />

        {/* NEW: Tetrahedrons */}
        <Tetra position={[3, -2, -2]} />
        <Tetra position={[-5.5, 4.5, -4]} />
        <Tetra position={[1.5, -5, -3]} />

        <OrbitParticles />
      </Canvas>
    </div>
  );
};

export default Floating3DScene;
