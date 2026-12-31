#include "lau_cl_platform.h"
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

cl_int lau_cl_init(lau_cl_env *env) {
    memset(env, 0, sizeof(*env));
    cl_int err;
    cl_uint num_platforms = 0;

    err = clGetPlatformIDs(0, NULL, &num_platforms);
    if (err != CL_SUCCESS || num_platforms == 0) {
        fprintf(stderr, "lau_cl: no OpenCL platforms found (err=%d)\n", err);
        return err == CL_SUCCESS ? -1 : err;
    }

    cl_platform_id *platforms = malloc(sizeof(cl_platform_id) * num_platforms);
    clGetPlatformIDs(num_platforms, platforms, NULL);

    /* Prefer GPU device */
    cl_device_type preferred[] = { CL_DEVICE_TYPE_GPU, CL_DEVICE_TYPE_CPU, CL_DEVICE_TYPE_ALL };
    int found = 0;
    for (int p = 0; p < (int)num_platforms && !found; p++) {
        for (int d = 0; d < 3 && !found; d++) {
            cl_device_id dev;
            if (clGetDeviceIDs(platforms[p], preferred[d], 1, &dev, NULL) == CL_SUCCESS) {
                env->platform = platforms[p];
                env->device = dev;
                env->device_type = preferred[d];
                found = 1;
            }
        }
    }
    free(platforms);

    if (!found) {
        fprintf(stderr, "lau_cl: no suitable device found\n");
        return -1;
    }

    /* Query names */
    clGetPlatformInfo(env->platform, CL_PLATFORM_NAME, sizeof(env->platform_name), env->platform_name, NULL);
    clGetDeviceInfo(env->device, CL_DEVICE_NAME, sizeof(env->device_name), env->device_name, NULL);

    /* Create context */
    env->context = clCreateContext(NULL, 1, &env->device, NULL, NULL, &err);
    if (err != CL_SUCCESS) {
        fprintf(stderr, "lau_cl: clCreateContext failed (%d)\n", err);
        return err;
    }

    /* Create command queue (OpenCL 1.2 compat) */
    env->queue = clCreateCommandQueue(env->context, env->device, 0, &err);
    if (err != CL_SUCCESS) {
        fprintf(stderr, "lau_cl: clCreateCommandQueue failed (%d)\n", err);
        clReleaseContext(env->context);
        return err;
    }

    return CL_SUCCESS;
}

void lau_cl_cleanup(lau_cl_env *env) {
    if (env->queue)    clReleaseCommandQueue(env->queue);
    if (env->context)  clReleaseContext(env->context);
    /* device is managed by platform, no release needed in 1.2 */
    memset(env, 0, sizeof(*env));
}

cl_program lau_cl_build_program(lau_cl_env *env, const char *source, const char *options, cl_int *err) {
    size_t len = strlen(source);
    cl_program prog = clCreateProgramWithSource(env->context, 1, &source, &len, err);
    if (!prog) return NULL;

    cl_int build_err = clBuildProgram(prog, 1, &env->device, options, NULL, NULL);
    if (build_err != CL_SUCCESS) {
        if (err) *err = build_err;
        /* Print build log */
        char log[4096];
        clGetProgramBuildInfo(prog, env->device, CL_PROGRAM_BUILD_LOG, sizeof(log), log, NULL);
        fprintf(stderr, "lau_cl: build failed (%d):\n%s\n", build_err, log);
        clReleaseProgram(prog);
        return NULL;
    }
    return prog;
}

void lau_cl_print_info(lau_cl_env *env) {
    printf("Platform: %s\n", env->platform_name);
    printf("Device:   %s (%s)\n", env->device_name,
           env->device_type == CL_DEVICE_TYPE_GPU ? "GPU" :
           env->device_type == CL_DEVICE_TYPE_CPU ? "CPU" : "Other");

    cl_ulong mem;
    clGetDeviceInfo(env->device, CL_DEVICE_GLOBAL_MEM_SIZE, sizeof(mem), &mem, NULL);
    printf("Memory:   %lu MB\n", (unsigned long)(mem / (1024*1024)));

    cl_uint compute_units;
    clGetDeviceInfo(env->device, CL_DEVICE_MAX_COMPUTE_UNITS, sizeof(compute_units), &compute_units, NULL);
    printf("Compute units: %u\n", compute_units);
}
