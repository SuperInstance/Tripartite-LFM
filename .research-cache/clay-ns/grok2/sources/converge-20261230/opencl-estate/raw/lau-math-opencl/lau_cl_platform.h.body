#ifndef LAU_CL_PLATFORM_H
#define LAU_CL_PLATFORM_H

#include <CL/cl.h>

/* Platform/device enumeration, context creation, program build */

typedef struct {
    cl_platform_id platform;
    cl_device_id   device;
    cl_context     context;
    cl_command_queue queue;
    cl_device_type  device_type;
    char           device_name[256];
    char           platform_name[256];
} lau_cl_env;

/* Initialize OpenCL environment. Prefer GPU, fall back to CPU.
   Returns CL_SUCCESS or an error code. */
cl_int lau_cl_init(lau_cl_env *env);

/* Release all resources in env */
void lau_cl_cleanup(lau_cl_env *env);

/* Build a program from source string. Returns compiled program or NULL. */
cl_program lau_cl_build_program(lau_cl_env *env, const char *source, const char *options, cl_int *err);

/* Print platform/device info to stdout */
void lau_cl_print_info(lau_cl_env *env);

#endif /* LAU_CL_PLATFORM_H */
