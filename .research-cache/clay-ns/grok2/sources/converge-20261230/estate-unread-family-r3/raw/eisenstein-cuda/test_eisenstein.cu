#include "eisenstein.cuh"
#include <stdio.h>
#include <assert.h>

// Test on CPU
void test_cpu() {
    // Test norm: (1,1) -> 1-1+1 = 1
    EisensteinInt z = eis_make(1, 1);
    assert(eis_norm(z) == 1);
    
    // Test norm: (2,3) -> 4-6+9 = 7
    z = eis_make(2, 3);
    assert(eis_norm(z) == 7);
    
    // Test multiply: (1,1)*(1,1) = (0,1) ... norm should be 1
    EisensteinInt z1 = eis_make(1, 1);
    EisensteinInt z2 = eis_make(1, 1);
    EisensteinInt prod = eis_multiply(z1, z2);
    assert(eis_norm(prod) == 1);  // |1+w|^2 = 1, (1+w)^2 has same norm
    
    // Test conjugate: conj(2,3) = (2-3, -3) = (-1, -3)
    EisensteinInt conj = eis_conjugate(eis_make(2, 3));
    assert(conj.a == -1);
    assert(conj.b == -3);
    
    // Test disk check: (1,0) with radius^2=1 -> on disk
    assert(eis_disk_check(eis_make(1, 0), 1) == 1);
    
    // Test disk check: (2,0) with radius^2=1 -> off disk
    assert(eis_disk_check(eis_make(2, 0), 1) == 0);
    
    // Test constraint check margin
    ConstraintCheck cc = eis_constraint_check(eis_make(1, 0), 2);
    assert(cc.satisfied == 1);
    assert(cc.margin == 1);  // 2 - 1 = 1
    
    // Test XOR dual
    int xor_result = eis_xor_dual(eis_make(1, 0), eis_make(3, 0), 2);
    assert(xor_result == 1);  // (1,0) on disk, (3,0) off disk -> XOR = 1
    
    printf("CPU tests: ALL PASSED\n");
}

// Test on GPU
__global__ void test_gpu_kernel(int* results) {
    // Test 1: norm
    results[0] = eis_norm(eis_make(1, 1));  // should be 1
    results[1] = eis_norm(eis_make(2, 3));  // should be 7
    
    // Test 2: disk check
    results[2] = eis_disk_check(eis_make(1, 0), 1);  // should be 1
    results[3] = eis_disk_check(eis_make(2, 0), 1);  // should be 0
    
    // Test 3: constraint check
    ConstraintCheck cc = eis_constraint_check(eis_make(1, 0), 2);
    results[4] = cc.satisfied;  // should be 1
    results[5] = cc.margin;     // should be 1
    
    // Test 4: multiply
    EisensteinInt prod = eis_multiply(eis_make(1, 1), eis_make(1, 1));
    results[6] = eis_norm(prod);  // should be 1
}

void test_gpu() {
    int* d_results;
    cudaMalloc(&d_results, 7 * sizeof(int));
    test_gpu_kernel<<<1, 1>>>(d_results);
    cudaDeviceSynchronize();
    
    int h_results[7];
    cudaMemcpy(h_results, d_results, 7 * sizeof(int), cudaMemcpyDeviceToHost);
    cudaFree(d_results);
    
    assert(h_results[0] == 1);   // norm(1,1) = 1
    assert(h_results[1] == 7);   // norm(2,3) = 7
    assert(h_results[2] == 1);   // on disk
    assert(h_results[3] == 0);   // off disk
    assert(h_results[4] == 1);   // satisfied
    assert(h_results[5] == 1);   // margin
    assert(h_results[6] == 1);   // multiply norm
    
    printf("GPU tests: ALL PASSED\n");
}

int main() {
    test_cpu();
    test_gpu();
    printf("All tests passed!\n");
    return 0;
}
