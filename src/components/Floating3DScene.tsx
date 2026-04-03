import { useRef, useMemo } from "react";
import { Canvas, useFrame } from "@react-three/fiber";
import { Float, MeshDistortMaterial, MeshWobbleMaterial, Edges } from "@react-three/drei";
import * as THREE from "three";

/* ── Small helper: a code bracket shape ── */
const CodeBracket = ({ position, color }: { position: [number, number, number]; color: string }) => {
  const ref = useRef<THREE.Group>(null!);
  const speed = useMemo(() => Math.random() * 0.3 + 0.1, []);
  useFrame((_, delta) => {
    ref.current.rotation.y += delta * speed;
    ref.current.rotation.x += delta * speed * 0.5;
  });
  return (
    <Float speed={2} rotationIntensity={1.5} floatIntensity={1.5}>
      <group ref={ref} position={position} scale={0.35}>
        {/* Left bracket */}
        <mesh position={[-0.4, 0, 0]}>
          <boxGeometry args={[0.08, 1, 0.08]} />
          <meshStandardMaterial color={color} metalness={0.8} roughness={0.2} />
        </mesh>
        <mesh position={[-0.55, 0.46, 0]} rotation={[0, 0, Math.PI / 4]}>
          <boxGeometry args={[0.08, 0.3, 0.08]} />
          <meshStandardMaterial color={color} metalness={0.8} roughness={0.2} />
        </mesh>
        <mesh position={[-0.55, -0.46, 0]} rotation={[0, 0, -Math.PI / 4]}>
          <boxGeometry args={[0.08, 0.3, 0.08]} />
          <meshStandardMaterial color={color} metalness={0.8} roughness={0.2} />
        </mesh>
        {/* Right bracket */}
        <mesh position={[0.4, 0, 0]}>
          <boxGeometry args={[0.08, 1, 0.08]} />
          <meshStandardMaterial color={color} metalness={0.8} roughness={0.2} />
        </mesh>
        <mesh position={[0.55, 0.46, 0]} rotation={[0, 0, -Math.PI / 4]}>
          <boxGeometry args={[0.08, 0.3, 0.08]} />
          <meshStandardMaterial color={color} metalness={0.8} roughness={0.2} />
        </mesh>
        <mesh position={[0.55, -0.46, 0]} rotation={[0, 0, Math.PI / 4]}>
          <boxGeometry args={[0.08, 0.3, 0.08]} />
          <meshStandardMaterial color={color} metalness={0.8} roughness={0.2} />
        </mesh>
        {/* Slash */}
        <mesh rotation={[0, 0, -0.3]}>
          <boxGeometry args={[0.06, 0.9, 0.06]} />
          <meshStandardMaterial color={color} metalness={0.8} roughness={0.2} />
        </mesh>
      </group>
    </Float>
  );
};

/* ── Wireframe icosahedron (neural network node) ── */
const NeuralNode = ({ position }: { position: [number, number, number] }) => {
  const ref = useRef<THREE.Mesh>(null!);
  useFrame((_, delta) => {
    ref.current.rotation.x += delta * 0.15;
    ref.current.rotation.z += delta * 0.1;
  });
  return (
    <Float speed={1.5} rotationIntensity={2} floatIntensity={2}>
      <mesh ref={ref} position={position} scale={0.5}>
        <icosahedronGeometry args={[1, 1]} />
        <meshStandardMaterial color="#C9A84C" wireframe transparent opacity={0.35} />
      </mesh>
    </Float>
  );
};

/* ── Distorted sphere (data blob) ── */
const DataBlob = ({ position }: { position: [number, number, number] }) => (
  <Float speed={2.5} rotationIntensity={1} floatIntensity={1.8}>
    <mesh position={position} scale={0.4}>
      <sphereGeometry args={[1, 32, 32]} />
      <MeshDistortMaterial color="#2D5A3D" distort={0.4} speed={2} transparent opacity={0.5} metalness={0.9} roughness={0.1} />
    </mesh>
  </Float>
);

/* ── Gear / cog shape ── */
const GearShape = ({ position }: { position: [number, number, number] }) => {
  const ref = useRef<THREE.Mesh>(null!);
  useFrame((_, delta) => {
    ref.current.rotation.z += delta * 0.3;
  });
  return (
    <Float speed={1.8} rotationIntensity={0.5} floatIntensity={1.2}>
      <mesh ref={ref} position={position} scale={0.3}>
        <torusGeometry args={[1, 0.15, 8, 6]} />
        <meshStandardMaterial color="#C9A84C" metalness={0.9} roughness={0.1} transparent opacity={0.4} />
        <Edges threshold={15} color="#C9A84C" />
      </mesh>
    </Float>
  );
};

/* ── Chip / PCB board ── */
const Chip = ({ position }: { position: [number, number, number] }) => {
  const ref = useRef<THREE.Group>(null!);
  useFrame((_, delta) => {
    ref.current.rotation.y += delta * 0.2;
  });
  return (
    <Float speed={1.2} rotationIntensity={1} floatIntensity={1.5}>
      <group ref={ref} position={position} scale={0.3}>
        <mesh>
          <boxGeometry args={[1.2, 0.1, 1.2]} />
          <meshStandardMaterial color="#1a3a25" metalness={0.7} roughness={0.3} />
        </mesh>
        {/* Pins */}
        {[-0.4, 0, 0.4].map((x) =>
          [-0.7, 0.7].map((z) => (
            <mesh key={`${x}-${z}`} position={[x, 0, z]}>
              <boxGeometry args={[0.08, 0.05, 0.15]} />
              <meshStandardMaterial color="#C9A84C" metalness={1} roughness={0} />
            </mesh>
          ))
        )}
        {[-0.7, 0.7].map((x) =>
          [-0.4, 0, 0.4].map((z) => (
            <mesh key={`${x}-${z}`} position={[x, 0, z]}>
              <boxGeometry args={[0.15, 0.05, 0.08]} />
              <meshStandardMaterial color="#C9A84C" metalness={1} roughness={0} />
            </mesh>
          ))
        )}
        {/* Center die */}
        <mesh position={[0, 0.08, 0]}>
          <boxGeometry args={[0.5, 0.06, 0.5]} />
          <meshStandardMaterial color="#C9A84C" metalness={0.9} roughness={0.1} transparent opacity={0.6} />
        </mesh>
      </group>
    </Float>
  );
};

/* ── Wobble torus (loading ring) ── */
const LoadingRing = ({ position }: { position: [number, number, number] }) => {
  const ref = useRef<THREE.Mesh>(null!);
  useFrame((_, delta) => {
    ref.current.rotation.x += delta * 0.4;
    ref.current.rotation.y += delta * 0.2;
  });
  return (
    <Float speed={3} rotationIntensity={2} floatIntensity={1}>
      <mesh ref={ref} position={position} scale={0.35}>
        <torusGeometry args={[1, 0.2, 16, 32]} />
        <MeshWobbleMaterial color="#C9A84C" factor={0.3} speed={2} transparent opacity={0.3} metalness={0.8} roughness={0.2} />
      </mesh>
    </Float>
  );
};

/* ── Terminal cursor block ── */
const TerminalCursor = ({ position }: { position: [number, number, number] }) => {
  const ref = useRef<THREE.Mesh>(null!);
  useFrame(({ clock }) => {
    ref.current.visible = Math.sin(clock.getElapsedTime() * 4) > 0;
    ref.current.rotation.y = clock.getElapsedTime() * 0.3;
  });
  return (
    <Float speed={2} rotationIntensity={0.5} floatIntensity={2}>
      <mesh ref={ref} position={position} scale={0.25}>
        <boxGeometry args={[0.5, 1, 0.1]} />
        <meshStandardMaterial color="#C9A84C" emissive="#C9A84C" emissiveIntensity={0.5} transparent opacity={0.5} />
      </mesh>
    </Float>
  );
};

/* ── Orbiting particles ── */
const OrbitParticles = () => {
  const ref = useRef<THREE.Points>(null!);
  const count = 200;
  const positions = useMemo(() => {
    const arr = new Float32Array(count * 3);
    for (let i = 0; i < count; i++) {
      const theta = Math.random() * Math.PI * 2;
      const phi = Math.random() * Math.PI;
      const r = 8 + Math.random() * 4;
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
      <bufferGeometry>
        <bufferAttribute attach="attributes-position" args={[positions, 3]} />
      </bufferGeometry>
      <pointsMaterial size={0.04} color="#C9A84C" transparent opacity={0.4} sizeAttenuation />
    </points>
  );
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
        <ambientLight intensity={0.4} />
        <directionalLight position={[5, 5, 5]} intensity={0.6} color="#C9A84C" />
        <pointLight position={[-5, -3, 3]} intensity={0.3} color="#2D5A3D" />

        {/* Objects scattered around the viewport */}
        <CodeBracket position={[-5, 3, -2]} color="#C9A84C" />
        <CodeBracket position={[5.5, -2.5, -3]} color="#2D5A3D" />
        <NeuralNode position={[4, 3.5, -1]} />
        <NeuralNode position={[-4.5, -3, -2]} />
        <DataBlob position={[-3, -1.5, -4]} />
        <DataBlob position={[3.5, 1, -3]} />
        <GearShape position={[-6, 1, -2]} />
        <GearShape position={[6, -1, -1]} />
        <Chip position={[0, 4, -3]} />
        <Chip position={[-2, -4, -2]} />
        <LoadingRing position={[5, 0.5, -4]} />
        <LoadingRing position={[-5.5, -2, -3]} />
        <TerminalCursor position={[2, -3.5, -1]} />
        <TerminalCursor position={[-3, 2.5, -2]} />
        <OrbitParticles />
      </Canvas>
    </div>
  );
};

export default Floating3DScene;
