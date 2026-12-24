package com.serviceestimator.backend;

import org.junit.jupiter.api.Test;
import org.springframework.boot.test.context.SpringBootTest;
import org.springframework.test.context.ActiveProfiles;

@SpringBootTest
@ActiveProfiles("test")
class BackendApplicationTests {

    @Test
    void contextLoads() {
	@Test
	void deliberateFailure() {
    		org.junit.jupiter.api.Assertions.fail("Testing CI merge protection");
	}
    }

}