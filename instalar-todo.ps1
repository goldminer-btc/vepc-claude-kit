# Instala el kit VEPC + las skills extra recomendadas (Windows).
# Uso: irm https://raw.githubusercontent.com/goldminer-btc/vepc-claude-kit/main/instalar-todo.ps1 | iex
irm https://raw.githubusercontent.com/goldminer-btc/vepc-claude-kit/main/instalar.ps1 | iex
Write-Host "-> heygen-com/hyperframes"; npx -y skills add heygen-com/hyperframes -g -a claude-code -y -s hyperframes hyperframes-cli hyperframes-registry media-use slideshow reverse-any-video style-sampling
Write-Host "-> remotion-dev/skills"; npx -y skills add remotion-dev/skills -g -a claude-code -y -s remotion-best-practices remotion-captions remotion-create remotion-render
Write-Host "-> Melvynx/video-agent-skills"; npx -y skills add Melvynx/video-agent-skills -g -a claude-code -y -s clips short-editing broll editing studio-setup studio-script
Write-Host "-> WyattBlue/auto-editor"; npx -y skills add WyattBlue/auto-editor -g -a claude-code -y -s auto-editor auto-editor-transcribe
Write-Host "-> digitalsamba/claude-code-video-toolkit"; npx -y skills add digitalsamba/claude-code-video-toolkit -g -a claude-code -y -s ffmpeg
Write-Host "-> bradautomates/claude-video"; npx -y skills add bradautomates/claude-video -g -a claude-code -y -s watch
Write-Host "-> coreyhaines31/marketingskills"; npx -y skills add coreyhaines31/marketingskills -g -a claude-code -y -s copywriting copy-editing content-strategy social video emails sms lead-magnets launch offers pricing marketing-ideas marketing-plan marketing-psychology customer-research community-marketing influencer-marketing referrals events onboarding churn-prevention product-marketing sales-enablement analytics ab-testing ad-creative cro image
Write-Host "-> getagentseal/founder-playbook"; npx -y skills add getagentseal/founder-playbook -g -a claude-code -y -s storybrand made-to-stick influence money-models
Write-Host "-> kostja94/marketing-skills"; npx -y skills add kostja94/marketing-skills -g -a claude-code -y -s tiktok-captions linkedin-posts youtube-seo video-marketing twitter-x-posts pinterest-posts growth-funnel creator-program affiliate-marketing retention-strategy
Write-Host "-> agricidaniel/claude-ads"; npx -y skills add agricidaniel/claude-ads -g -a claude-code -y -s ads ads-meta ads-tiktok ads-youtube ads-google ads-creative ads-generate ads-plan ads-budget ads-audit ads-landing ads-test ads-competitor ads-research ads-report
Write-Host "-> themattberman/meta-ads-kit"; npx -y skills add themattberman/meta-ads-kit -g -a claude-code -y -s meta-ads ad-copy-generator ad-creative-monitor budget-optimizer pixel-capi
Write-Host "-> kostja94/marketing-skills"; npx -y skills add kostja94/marketing-skills -g -a claude-code -y -s tiktok-ads youtube-ads google-ads
Write-Host "-> mvanhorn/last30days-skill"; npx -y skills add mvanhorn/last30days-skill -g -a claude-code -y -s last30days
Write-Host "-> Panniantong/Agent-Reach"; npx -y skills add Panniantong/Agent-Reach -g -a claude-code -y -s agent-reach
Write-Host "-> anthropics/skills"; npx -y skills add anthropics/skills -g -a claude-code -y -s pdf docx pptx xlsx canvas-design brand-guidelines
Write-Host "-> vercel-labs/agent-skills"; npx -y skills add vercel-labs/agent-skills -g -a claude-code -y -s deploy-to-vercel web-design-guidelines
Write-Host "-> higgsfield-ai/skills"; npx -y skills add higgsfield-ai/skills -g -a claude-code -y -s higgsfield-generate higgsfield-brandkit higgsfield-video-explainer higgsfield-youtube-thumbnail
Write-Host "-> vercel-labs/skills"; npx -y skills add vercel-labs/skills -g -a claude-code -y -s find-skills
Write-Host "-> 1Password/SCAM"; npx -y skills add 1Password/SCAM -g -a claude-code -y -s security-awareness
Write-Host "Listo. Reinicia Claude y escribe: Usa la skill vepc-inicio."
