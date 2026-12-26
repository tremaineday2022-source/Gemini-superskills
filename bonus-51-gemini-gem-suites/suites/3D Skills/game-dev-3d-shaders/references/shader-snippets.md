# Production Real-Time Shader Snippets (Anime, PBR, Aura VFX)

## 1. Anime Cel-Shaded Fragment Shader (GLSL / Three.js `ShaderMaterial`)

```glsl
uniform vec3 uBaseColor;
uniform vec3 uShadowTint;      // e.g. vec3(0.48, 0.42, 0.65) - never pure black!
uniform vec3 uTerminatorTint;  // e.g. vec3(0.95, 0.45, 0.35) - subtle warm SSS band
uniform vec3 uRimColor;        // e.g. vec3(0.45, 0.90, 1.0)
uniform vec3 uLightDir;        // Normalized world light direction
uniform float uShadowThreshold;// e.g. 0.05
uniform float uShadowSoftness; // 0.02 crisp anime, 0.14 soft Ghibli
uniform float uSpecSize;       // e.g. 0.96
uniform float uRimPower;       // e.g. 3.5

varying vec3 vWorldNormal;
varying vec3 vWorldPos;

void main() {
    vec3 N = normalize(vWorldNormal);
    vec3 L = normalize(uLightDir);
    vec3 V = normalize(cameraPosition - vWorldPos);
    vec3 H = normalize(L + V);

    float ndotl = dot(N, L);
    float lit = smoothstep(uShadowThreshold - uShadowSoftness,
                           uShadowThreshold + uShadowSoftness, ndotl);

    // Subtle warm subsurface terminator band right along shadow edge
    float termBand = smoothstep(0.14, 0.0, abs(ndotl - uShadowThreshold)) * 0.25;

    vec3 shadowCol = uBaseColor * uShadowTint;
    vec3 color = mix(shadowCol, uBaseColor, lit);
    color = mix(color, color * uTerminatorTint * 1.4, termBand);

    // Crisp stylized specular highlight
    float spec = smoothstep(uSpecSize, uSpecSize + 0.015, max(dot(N, H), 0.0)) * lit;
    color += vec3(1.0) * spec * 0.55;

    // Directional silhouette rim light
    float fresnel = pow(1.0 - max(dot(N, V), 0.0), uRimPower);
    float rim = smoothstep(0.45, 0.55, fresnel * max(ndotl + 0.35, 0.0));
    color += uRimColor * rim * 0.65;

    gl_FragColor = vec4(color, 1.0);
}
```

## 2. Inverted-Hull Anime Outline Vertex Shader (GLSL)

```glsl
// Render with side: THREE.BackSide
uniform float uOutlineWidth; // e.g. 0.008 in meters
void main() {
    vec4 mvPos = modelViewMatrix * vec4(position, 1.0);
    // Keep outline thickness visually stable across camera distance
    float distScale = clamp(-mvPos.z * 0.25, 0.5, 2.5);
    vec3 extruded = position + normalize(normal) * (uOutlineWidth * distScale);
    gl_Position = projectionMatrix * modelViewMatrix * vec4(extruded, 1.0);
}
```

## 3. Ethereal / Cyberpunk Fresnel Aura & Dissolve Fragment (GLSL)

```glsl
uniform float uTime;
uniform float uDissolve;    // 0.0 = solid, 1.0 = dissolved
uniform vec3 uAuraColor;    // e.g. vec3(0.0, 0.92, 1.0)
uniform vec3 uCoreColor;    // e.g. vec3(0.95, 1.0, 1.0)
varying vec3 vWorldNormal;
varying vec3 vWorldPos;
varying vec2 vUv;

float hash(vec2 p) {
    return fract(sin(dot(p, vec2(127.1, 311.7))) * 43758.5453);
}
float vnoise(vec2 p) {
    vec2 i = floor(p), f = fract(p);
    f = f * f * (3.0 - 2.0 * f);
    return mix(mix(hash(i), hash(i + vec2(1.0, 0.0)), f.x),
               mix(hash(i + vec2(0.0, 1.0)), hash(i + vec2(1.0, 1.0)), f.x), f.y);
}

void main() {
    float n = 0.6 * vnoise(vUv * 8.0 + vec2(0.0, -uTime * 0.8))
            + 0.4 * vnoise(vUv * 18.0 + vec2(uTime * 0.4, -uTime * 1.4));
    if (n < uDissolve) discard;

    float edge = 1.0 - smoothstep(uDissolve, uDissolve + 0.07, n);
    vec3 N = normalize(vWorldNormal);
    vec3 V = normalize(cameraPosition - vWorldPos);
    float fresnel = pow(1.0 - max(dot(N, V), 0.0), 2.8);

    vec3 col = uAuraColor * (0.25 + fresnel * 1.4) + uCoreColor * edge * 2.2;
    float alpha = clamp(fresnel * 0.85 + edge, 0.12, 1.0);
    gl_FragColor = vec4(col, alpha);
}
```

## 4. Godot 4 Spatial Anime Cel Shader (`shader_type spatial;`)

```gdshader
shader_type spatial;
render_mode diffuse_toon, specular_toon;

uniform vec4 base_color : source_color = vec4(0.92, 0.88, 0.85, 1.0);
uniform vec4 shadow_tint : source_color = vec4(0.45, 0.40, 0.62, 1.0);
uniform vec4 rim_color : source_color = vec4(0.4, 0.85, 1.0, 1.0);
uniform float shadow_cut : hint_range(-0.5, 0.5) = 0.05;
uniform float shadow_soft : hint_range(0.005, 0.25) = 0.03;

void fragment() {
    ALBEDO = base_color.rgb;
}

void light() {
    float ndotl = dot(NORMAL, LIGHT);
    float lit = smoothstep(shadow_cut - shadow_soft, shadow_cut + shadow_soft, ndotl * ATTENUATION);
    vec3 tint = mix(shadow_tint.rgb, vec3(1.0), lit);
    DIFFUSE_LIGHT += ALBEDO * tint * LIGHT_COLOR / PI;

    float fresnel = pow(1.0 - clamp(dot(NORMAL, VIEW), 0.0, 1.0), 3.5);
    float rim = smoothstep(0.45, 0.55, fresnel * max(ndotl + 0.3, 0.0));
    SPECULAR_LIGHT += rim_color.rgb * rim * 0.6 * LIGHT_COLOR;
}
```
