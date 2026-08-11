package com.turyn.inventoryflow.security;

import org.springframework.beans.factory.annotation.Value;
import org.springframework.context.annotation.Bean;
import org.springframework.context.annotation.Configuration;
import org.springframework.http.HttpMethod;
import org.springframework.security.config.Customizer;
import org.springframework.security.config.annotation.web.builders.HttpSecurity;
import org.springframework.security.config.http.SessionCreationPolicy;
import org.springframework.security.core.userdetails.User;
import org.springframework.security.core.userdetails.UserDetails;
import org.springframework.security.core.userdetails.UserDetailsService;
import org.springframework.security.crypto.bcrypt.BCryptPasswordEncoder;
import org.springframework.security.crypto.password.PasswordEncoder;
import org.springframework.security.provisioning.InMemoryUserDetailsManager;
import org.springframework.security.web.SecurityFilterChain;

@Configuration
public class SecurityConfig {

    @Bean
    SecurityFilterChain securityFilterChain(HttpSecurity http) throws Exception {
        http
                .csrf(csrf -> csrf.disable())
                .sessionManagement(session -> session.sessionCreationPolicy(SessionCreationPolicy.STATELESS))
                .authorizeHttpRequests(authorize -> authorize
                        .requestMatchers("/api/health").permitAll()
                        .requestMatchers(HttpMethod.GET, "/api/products/**").hasAnyRole("READONLY", "OPERATOR")
                        .requestMatchers(HttpMethod.POST, "/api/products/**", "/api/orders/**", "/api/payments/**")
                        .hasRole("OPERATOR")
                        .anyRequest().authenticated()
                )
                .httpBasic(Customizer.withDefaults());
        return http.build();
    }

    @Bean
    PasswordEncoder passwordEncoder() {
        return new BCryptPasswordEncoder();
    }

    @Bean
    UserDetailsService userDetailsService(
            PasswordEncoder passwordEncoder,
            @Value("${inventoryflow.security.operator.username}") String operatorUsername,
            @Value("${inventoryflow.security.operator.password}") String operatorPassword,
            @Value("${inventoryflow.security.readonly.username}") String readonlyUsername,
            @Value("${inventoryflow.security.readonly.password}") String readonlyPassword) {
        UserDetails operator = User.withUsername(operatorUsername)
                .password(passwordEncoder.encode(operatorPassword))
                .roles("OPERATOR")
                .build();
        UserDetails readonly = User.withUsername(readonlyUsername)
                .password(passwordEncoder.encode(readonlyPassword))
                .roles("READONLY")
                .build();
        return new InMemoryUserDetailsManager(operator, readonly);
    }
}
