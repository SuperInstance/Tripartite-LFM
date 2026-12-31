#include "lau_cl_fleet.h"
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

/* ---- OpenCL kernel source ---- */
static const char *fleet_kernels =
"typedef struct {\n"
"    float x, y;\n"
"    float vx, vy;\n"
"    float target_x, target_y;\n"
"    int active;\n"
"} agent_t;\n"
"\n"
"__kernel void fleet_update(\n"
"    __global agent_t *agents,\n"
"    const int count,\n"
"    const float dt,\n"
"    const float damping,\n"
"    const float max_speed,\n"
"    const float arrival_radius)\n"
"{\n"
"    int i = get_global_id(0);\n"
"    if (i >= count || !agents[i].active) return;\n"
"\n"
"    float dx = agents[i].target_x - agents[i].x;\n"
"    float dy = agents[i].target_y - agents[i].y;\n"
"    float dist = sqrt(dx * dx + dy * dy);\n"
"\n"
"    if (dist < arrival_radius) {\n"
"        agents[i].vx *= 0.5f;\n"
"        agents[i].vy *= 0.5f;\n"
"        return;\n"
"    }\n"
"\n"
"    /* Steering force toward target */\n"
"    float speed = max_speed;\n"
"    if (dist < max_speed * 2.0f)\n"
"        speed = dist * 0.5f;\n"
"\n"
"    float desired_vx = (dx / dist) * speed;\n"
"    float desired_vy = (dy / dist) * speed;\n"
"\n"
"    /* Blend with current velocity (damping) */\n"
"    agents[i].vx = agents[i].vx * damping + desired_vx * (1.0f - damping);\n"
"    agents[i].vy = agents[i].vy * damping + desired_vy * (1.0f - damping);\n"
"\n"
"    /* Integrate position */\n"
"    agents[i].x += agents[i].vx * dt;\n"
"    agents[i].y += agents[i].vy * dt;\n"
"}\n"
"\n"
/* Batch distance computation: compute distance from each agent to its target */
"__kernel void fleet_distances(\n"
"    __global const agent_t *agents,\n"
"    __global float *distances,\n"
"    const int count)\n"
"{\n"
"    int i = get_global_id(0);\n"
"    if (i >= count) return;\n"
"    if (!agents[i].active) { distances[i] = -1.0f; return; }\n"
"    float dx = agents[i].target_x - agents[i].x;\n"
"    float dy = agents[i].target_y - agents[i].y;\n"
"    distances[i] = sqrt(dx * dx + dy * dy);\n"
"}\n"
;

cl_int lau_cl_fleet_update(lau_cl_env *env,
                            lau_agent *agents,
                            int count,
                            float dt, float damping) {
    cl_int err;
    cl_program prog = lau_cl_build_program(env, fleet_kernels, NULL, &err);
    if (!prog) return err;

    cl_kernel kernel = clCreateKernel(prog, "fleet_update", &err);
    if (err != CL_SUCCESS) { clReleaseProgram(prog); return err; }

    size_t bytes = count * sizeof(lau_agent);
    cl_mem buf = clCreateBuffer(env->context, CL_MEM_READ_WRITE | CL_MEM_COPY_HOST_PTR,
                                 bytes, agents, &err);

    int icount = count;
    float max_speed = 5.0f;
    float arrival_radius = 0.1f;

    clSetKernelArg(kernel, 0, sizeof(cl_mem), &buf);
    clSetKernelArg(kernel, 1, sizeof(int), &icount);
    clSetKernelArg(kernel, 2, sizeof(float), &dt);
    clSetKernelArg(kernel, 3, sizeof(float), &damping);
    clSetKernelArg(kernel, 4, sizeof(float), &max_speed);
    clSetKernelArg(kernel, 5, sizeof(float), &arrival_radius);

    size_t global = ((count + 63) / 64) * 64;
    err = clEnqueueNDRangeKernel(env->queue, kernel, 1, NULL, &global, NULL, 0, NULL, NULL);
    if (err == CL_SUCCESS) {
        clEnqueueReadBuffer(env->queue, buf, CL_TRUE, 0, bytes, agents, 0, NULL, NULL);
        clFinish(env->queue);
    }

    clReleaseMemObject(buf);
    clReleaseKernel(kernel);
    clReleaseProgram(prog);
    return err;
}
