# -*- coding: utf-8 -*-
# Specific answers for questions 17-26

BATCH_17_26 = {

    17: """**Wprowadzenie**

Zagrożenia dla bezpieczeństwa sieci teleinformatycznych ewoluują wraz z rozwojem technologii i wzrostem wyrafinowania ataków. Współczesne sieci narażone są na wielowarstwowe zagrożenia, od podstawowych ataków DDoS po zaawansowane APT (Advanced Persistent Threats) wykorzystujące zero-day exploits.

**Omówienie szczegółowe**

Najczęstsze zagrożenia dla sieci:

1. **Ataki DDoS (Distributed Denial of Service)**
- Przeciążenie zasobów serwera lub łącza sieciowego
- Amplification attacks (DNS, NTP, memcached) - współczynnik wzmocnienia 50000x
- Botnet armies (Mirai) - miliony zainfekowanych urządzeń IoT
- Volumetric attacks (Tbps skala), protocol attacks (SYN flood), application layer attacks (HTTP flood)
- Obrona: CDN (CloudFlare, Akamai), scrubbing centers, anycast routing, rate limiting

2. **Man-in-the-Middle (MITM)**
- Przechwytywanie komunikacji między dwiema stronami
- ARP spoofing w sieciach LAN
- Rogue Wi-Fi Access Points ("Evil Twin")
- SSL stripping attacks - downgrade z HTTPS do HTTP
- DNS spoofing i cache poisoning
- Ochrona: HTTPS Strict Transport Security (HSTS), certificate pinning, VPN, DNSSEC

3. **Ataki na warstwie aplikacji**
- SQL Injection - manipulacja zapytaniami bazy danych
- Cross-Site Scripting (XSS) - wstrzykiwanie JavaScript
- Cross-Site Request Forgery (CSRF)
- Remote Code Execution (RCE)
- Path traversal, command injection
- Zabezpieczenie: input validation, prepared statements, WAF, OWASP Top 10 compliance

4. **Malware i ransomware**
- Wirusy, trojany, rootkity, spyware, adware
- Ransomware szyfrujące dane (WannaCry, Ryuk, REvil) - średni okup $200k
- Cryptojackers - mining kryptowalut na zainfekowanych systemach
- Fileless malware - działające w pamięci RAM bez plików
- Obrona: EDR (Endpoint Detection & Response), network segmentation, backup 3-2-1 rule

5. **Social engineering i phishing**
- Spear phishing - targetowane ataki na konkretne osoby
- Whaling - ataki na top management, CEO fraud
- Pretexting, baiting, quid pro quo
- Business Email Compromise (BEC) - średnie straty $120k
- Przeciwdziałanie: Security Awareness Training, email filtering (DMARC, SPF, DKIM), simulation drills

6. **Insider threats**
- Celowe sabotowanie przez pracowników (28% breaches)
- Nieświadome naruszenia przez nieuprawniony dostęp
- Privilege abuse
- Mitigacja: least privilege principle, monitoring user behavior (UEBA), data loss prevention (DLP)

**Aspekty techniczne**

Defense in Depth strategy:

**Warstwa perimetrowa:**
- Next-Gen Firewall (NGFW) z deep packet inspection
- Intrusion Prevention System (IPS) - Snort, Suricata
- DMZ dla publicznie dostępnych serwerów
- VPN koncentrators z MFA

**Warstwa sieciowa:**
- Network segmentation i micro-segmentation
- VLANs z 802.1X authentication
- Network Access Control (NAC)
- Zero Trust Network Access (ZTNA)

**Warstwa aplikacyjna:**
- Web Application Firewall (WAF) - ModSecurity, Cloudflare
- API Gateway z rate limiting i authentication
- Content Security Policy (CSP)
- Security headers (X-Frame-Options, X-XSS-Protection)

**Monitoring i response:**
- SIEM (Security Information and Event Management) - Splunk, ELK
- SOC (Security Operations Center) 24/7
- Threat intelligence feeds
- Incident Response Plan (NIST 800-61)

**Standardy i compliance:**
- ISO/IEC 27001 - Information Security Management
- NIST Cybersecurity Framework
- CIS Controls (20 critical security controls)
- PCI DSS dla payment card industry

**Metryki bezpieczeństwa:**
- MTTD (Mean Time to Detect) - target <15 minut
- MTTR (Mean Time to Respond) - target <1 godzina
- Vulnerability window - czas od discovery do patch
- Attack surface area
- Security posture score

**Podsumowanie**

Bezpieczeństwo sieci wymaga wielowarstwowego podejścia łączącego technologie, procesy i szkolenie ludzi. Najważniejsza zasada: assume breach - zakładaj, że atak się uda i przygotuj odpowiedź incydentową. Kluczowy błąd to poleganie wyłącznie na perimeter defense (firewall) - nowoczesne zagrożenia wymagają Zero Trust i defense in depth.""",

    18: """**Wprowadzenie**

Testowanie oprogramowania to systematyczna weryfikacja jakości, poprawności i wydajności systemu względem wymagań. Automatyzacja testów rewolucjonizuje proces wytwarzania software, umożliwiając szybsze wykrywanie błędów, częstsze releases i wyższą pewność jakości produktu.

**Omówienie szczegółowe**

Rodzaje testów w procesie wytwarzania:

1. **Testy jednostkowe (Unit Tests)**
- Testowanie pojedynczych funkcji/metod w izolacji
- Najszybsze (milisekundy), najtańsze
- Test-Driven Development (TDD) - Red-Green-Refactor cycle
- Mocking dependencies (Mockito, unittest.mock)
- Frameworks: JUnit (Java), pytest (Python), Jest (JavaScript), NUnit (.NET)
- Coverage target: >80% dla krytycznego kodu, 100% dla core logic
- Przykład: testowanie funkcji calculateDiscount() z różnymi input values

2. **Testy integracyjne (Integration Tests)**
- Weryfikacja współpracy między modułami/komponentami
- Testowanie API endpoints, database operations, message queues
- In-memory databases (H2, SQLite) dla szybszych testów
- Test containers (Testcontainers library) dla realistic environments
- Contract testing (Pact) dla microservices
- Execution time: sekundy do minut
- Przykład: test RESTful API endpoint z rzeczywistą bazą danych

3. **Testy end-to-end (E2E)**
- Symulacja kompletnych user journeys
- Browser automation: Selenium, Cypress, Playwright, Puppeteer
- Critical paths: user registration, login, checkout, payment
- Flakiness problem - false negatives z powodu timing issues
- Page Object Model pattern dla maintainability
- Execution: minuty do godzin
- Przykład: test pełnego flow zakupowego od dodania do koszyka do potwierdzenia płatności

4. **Testy wydajnościowe (Performance)**
- **Load testing** - zachowanie pod normalnym obciążeniem (expected users)
- **Stress testing** - przekroczenie limitów do failure point
- **Spike testing** - nagłe wzrosty obciążenia
- **Soak testing** - długotrwałe obciążenie (12-48h) dla wykrycia memory leaks
- Tools: JMeter, Gatling, k6, Locust
- Metryki: throughput (req/s), latency (p50, p95, p99), error rate, resource utilization
- Przykład: symulacja 10000 concurrent users przez 1 godzinę

5. **Testy bezpieczeństwa (Security)**
- **SAST** (Static Application Security Testing) - analiza kodu źródłowego
- **DAST** (Dynamic Application Security Testing) - testowanie running application
- **SCA** (Software Composition Analysis) - dependency scanning
- **Penetration testing** - symulowane ataki hackerskie
- Tools: OWASP ZAP, Burp Suite, Snyk, SonarQube
- OWASP Top 10 verification: SQL injection, XSS, CSRF, broken authentication

6. **Testy akceptacyjne (UAT - User Acceptance Testing)**
- Weryfikacja przez end users czy system spełnia business requirements
- Behavior-Driven Development (BDD) - Cucumber, SpecFlow
- Given-When-Then scenarios
- Alpha testing (internal) i Beta testing (external users)

**Korzyści automatyzacji testów:**

**Regression prevention:**
- Wykrywanie błędów wprowadzonych przez nowe zmiany
- Safety net przy refactoring
- Confidence przy merges i deployments

**Faster feedback:**
- Wyniki testów w minutach zamiast dni manual testing
- Immediate notification przy failures
- Pull Request checks - testy przed merge

**Cost reduction:**
- ROI: 5-10x redukcja kosztów testing w długim terminie
- Manual testing: $50-100/godzina, automation: $10-20/godzina amortyzacji
- Możliwość testowania 24/7 bez human intervention

**Better coverage:**
- Automated tests mogą sprawdzić więcej scenariuszy niż manual
- Data-driven testing - tysiące kombinacji inputs
- Cross-browser testing (BrowserStack, Sauce Labs)

**Documentation:**
- Tests jako living documentation
- Przykłady użycia API/funkcji
- Specification by example

**Aspekty techniczne**

Test Pyramid (Mike Cohn):
- 70% Unit tests - szybkie, tanie, wiele
- 20% Integration tests - średnia speed/cost
- 10% E2E tests - wolne, drogie, łamliwe
- Anti-pattern: Ice Cream Cone (za dużo E2E)

CI/CD integration:
- GitHub Actions, GitLab CI, Jenkins, CircleCI
- Automated test runs on every commit/PR
- Branch protection rules - wymagane passing tests przed merge
- Deployment gates - production deploy tylko po green tests
- Parallel test execution dla szybszości

Test automation tools ecosystem:
- Test runners: Jest, pytest, Mocha, JUnit
- Assertion libraries: Chai, AssertJ, Hamcrest
- Mocking: Mockito, Sinon, unittest.mock
- Test data generation: Faker, Factory Boy
- Coverage reports: Istanbul, Coverage.py, JaCoCo
- Visual regression: Percy, Chromatic

Best practices:
- F.I.R.S.T. principles - Fast, Independent, Repeatable, Self-validating, Timely
- AAA pattern - Arrange, Act, Assert
- One assertion per test (gdy możliwe)
- Descriptive test names - test_should_return_discount_when_premium_user()
- Test isolation - no shared state
- Avoid test interdependencies
- Clean test data after each test

**Podsumowanie**

Automatyzacja testów jest fundamentem współczesnego software development, umożliwiając Continuous Delivery i DevOps practices. Kluczowe jest zbalansowanie test pyramid - zbyt wiele slow E2E tests spowalnia pipeline. Najczęstszy błąd to testowanie UI zamiast business logic - unit testy powinny dominować. Test automation to inwestycja zwracająca się wielokrotnie przez redukcję bugs w production i pewność przy deployments.""",

}
