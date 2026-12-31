#ifndef LAU_CL_FLEET_H
#define LAU_CL_FLEET_H

#include "lau_cl_platform.h"

#define LAU_FLEET_MAX_AGENTS 1000

typedef struct {
    float x, y;          /* position */
    float vx, vy;        /* velocity */
    float target_x, target_y;  /* target position */
    int   active;
} lau_agent;

/* Batched agent update: move agents toward targets with damping.
   agents: array of LAU_FLEET_MAX_AGENTS agents
   dt: timestep
   damping: velocity damping factor (0-1) */
cl_int lau_cl_fleet_update(lau_cl_env *env,
                            lau_agent *agents,
                            int count,
                            float dt, float damping);

#endif /* LAU_CL_FLEET_H */
