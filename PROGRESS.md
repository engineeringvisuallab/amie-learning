# PROGRESS (step order)
Done:
- Step 0: Purpose agreed, topic families listed from Math-I papers 2021-2026.
- Step 1: Example lesson built: wire into circle + square (AMIE 2026 Q3(c)), 8 parts, live slider and graph.
- Step 2: HANDOFF.md, LESSON_TEMPLATE.md and exam-answer format example created.
- Step 2b: GitHub-ready package (index.html home, README, LICENSE, PUBLISH_ON_GITHUB.md). Pages: Settings > Pages > main / root.
- Step 2c: Voice-teacher requirement recorded in HANDOFF.md section 3b (not yet built).
- Step 3a DONE: wire lesson now has Play button, English browser voice (Web Speech API), step-synced auto animation, captions, speed, replay, pause; Next/Back still manual. Pattern: narration list N[], animation keyframes K[], runStep() advances when speech ends. Use this as the model for all lessons. Not yet tested on all devices; voice quality depends on device.
- Step 3c DONE (v0.7): solution panel restyled as a true exam answer script (see HANDOFF 3d).
- Step 5a DONE (v0.8): 3D lesson lessons/math1/vectors-moment (AMIE 2026 Q6(b), moment of two forces; own lightweight 3D, drag to rotate, voice + exam-script solution). Added to index.html. Not yet tested by owner. Note: the question says 'concurrent forces' but gives two different points A and B; solved with each force at its own point.
- Step 5b DONE (v0.9): 3D lesson lessons/math1/vectors-torque-axis (AMIE 2026 Q6(c), torque about line PQ = tau.n = 25*sqrt3/sqrt17 = 10.50). Built from vectors-moment template (reuse it: copy lesson.html, replace SOL/N/T/data/draw()). Not yet tested by owner.
- Step 5c DONE (v1.0): 3D lesson lessons/math1/planes-skew-lines (AMIE Apr 2023 Q7(c): lines (x-1)/2=(y-2)/3=(z-3)/4 and (x-2)/3=(y-4)/4=(z-5)/5, shortest distance = 1/sqrt6; feet of common perpendicular C1(5/3,3,13/3), C2(3/2,10/3,25/6)). Not yet tested by owner.
- Step 5d DONE (v1.1): 3D lesson lessons/math1/plane-perpendicular (AMIE 2026 Q7(b): plane through (-1,3,2) perpendicular to x+2y+2z-5=0 and 3x+3y+2z-8=0 => 2x-4y+3z+8=0; normal N = n1 x n2 = (-2,4,-3) is along the ridge line of the two planes). Not yet tested by owner.
- Step 6a DONE (v1.2): lesson lessons/math1/partial-derivatives (AMIE Oct 2024 Q3(a): u=f(y-z,z-x,x-y) => u_x+u_y+u_z=0; picture: point slides along (1,1,1), u constant, gradient perpendicular to diagonal). Not yet tested by owner.
- Step 6b DONE (v1.3): lesson lessons/math1/euler-homogeneous (AMIE 2026 Q3(b): u=x/y+y/z+z/x, degree 0, x u_x+y u_y+z u_z = 0; picture: zoom along a ray, graph of t^n curves, tangent at t=1). Not yet tested by owner.
- Step 6c DONE (v1.4): lesson lessons/math1/taylor-series (AMIE Apr 2024 Q2(b): sin x in powers of (x-pi/2) = 1 - h^2/2! + h^4/4! - ...; 2D animated graph, polynomials T0..T8 added step by step, live gap display). Not yet tested by owner.
- Step 7 DONE (v1.5): remaining 2026 paper questions built with the template/build script: Q1(a) continuity-sign, Q1(b) leibnitz-atan, Q1(c) derivative-atan-ratio, Q2(a) rolle-piecewise, Q2(b) maclaurin-logistic, Q2(c) limit-lhopital, Q4(a) tangent-normal-curve, Q4(b) astroid-pedal, Q4(c) asymptotes-cubic, Q5(a) midpoints-quadrilateral, Q5(b) orthonormal-vectors, Q6(a) triple-product, Q7(a) point-line-distance, Q7(c) skew-lines-planes. Q3(a) is covered by the partial-derivatives lesson. Earlier: Q3(b) Euler, Q3(c) wire, Q6(b) moment, Q6(c) torque, Q7(b) plane. All run in a stubbed-browser test; not yet tested by owner on real devices.
- Step 7b DONE (v1.6): Q5(c) coplanar-unit-vector built with this reading: a=2i+j-k, b=i+j+2k (so c=a+b), unit vector coplanar with a,b and perpendicular to c => +-(i-3k)/sqrt10. The scan was unclear; owner should confirm the printed b and wording. The 2026 paper is now fully covered.
- OPEN: confirm Q1(c) fraction is 2cos2x/(1+sin x) as printed, and Q3(a) third argument.
Next (in order):
- Step 3b DONE (v0.6): split-screen wire lesson: left = scene + graph, right = BUET-pattern solution lines revealed one by one in sync with the voice, current lines highlighted, final boxed answer. Model for all lessons. Not yet tested by owner.
- (was) Step 3b: Rebuild wire lesson as split-screen (real example left, BUET-pattern solution animated line by line on the right, synced with voice). This also covers the old 'Exam answer tab' step. Then use it as the model for all lessons.
- Step 3: Add an "Exam answer" tab inside the wire lesson using reference/exam_answer_example_wire.md.
- Step 4: Grow shared site shell (topic menu, common style); basic index.html already exists.
- Step 5: More 3D lessons: work done, pair of planes, direction cosines. Calculus topics remaining: curvature, asymptotes, tangent/normal, Maclaurin (e^x/(1+e^x)), limits, continuity/differentiability, Rolle/MVT, Leibnitz.
- Step 6: Remaining topic families one by one (section 2 of HANDOFF.md), each with lesson + exam answer.
- Step 7: GitHub publishing guide for the owner.
Open question for owner: English only, or English + Bangla explanations?
