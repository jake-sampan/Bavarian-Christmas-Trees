<?php
/**
 * One-time importer for the Bavarian Christmas Trees static site into Elementor.
 *
 *   /?bct_setup=install&key=bct-local   activate Elementor Pro + child theme, settings, media
 *   /?bct_setup=content&key=bct-local   (re)build pages, header/footer templates, site CSS
 *   /?bct_setup=content&key=bct-local&only=our-story   rebuild just that page (comma-separate several)
 *
 * Only runs on the Local (.local) site. Delete this file when the import is done.
 */

defined( 'ABSPATH' ) || exit;

add_action( 'init', function () {
	if ( empty( $_GET['bct_setup'] ) || ( $_GET['key'] ?? '' ) !== 'bct-local' ) {
		return;
	}
	if ( ! preg_match( '/\.local$/', wp_parse_url( home_url(), PHP_URL_HOST ) ) ) {
		wp_die( 'bct-setup only runs on the Local site.' );
	}
	require_once ABSPATH . 'wp-admin/includes/plugin.php';
	require_once ABSPATH . 'wp-admin/includes/image.php';
	require_once ABSPATH . 'wp-admin/includes/file.php';
	require_once ABSPATH . 'wp-admin/includes/media.php';

	$admins = get_users( [ 'role' => 'administrator', 'number' => 1, 'fields' => 'ID' ] );
	if ( $admins ) {
		wp_set_current_user( (int) $admins[0] );
	}
	header( 'Content-Type: text/plain; charset=utf-8' );
	$step = sanitize_key( $_GET['bct_setup'] );
	try {
		if ( 'install' === $step ) {
			bct_step_install();
		} elseif ( 'content' === $step ) {
			bct_step_content();
		}
	} catch ( Throwable $e ) {
		echo 'ERROR: ' . $e->getMessage() . ' @ ' . $e->getFile() . ':' . $e->getLine() . "\n";
	}
	exit;
}, 99 );

function bct_log( $msg ) {
	echo $msg . "\n";
}

function bct_id() {
	return substr( md5( uniqid( '', true ) . wp_rand() ), 0, 7 );
}

function bct_step_install() {
	$r = activate_plugin( 'elementor-pro/elementor-pro.php' );
	bct_log( 'Elementor Pro: ' . ( is_wp_error( $r ) ? $r->get_error_message() : 'active' ) );

	switch_theme( 'bavarian-christmas-trees' );
	bct_log( 'Theme: ' . get_stylesheet() );

	update_option( 'blogdescription', 'A family Christmas tree farm in Tallahassee' );
	update_option( 'elementor_disable_color_schemes', 'yes' );
	update_option( 'elementor_disable_typography_schemes', 'yes' );
	update_option( 'elementor_onboarded', true );
	update_option( 'elementor_google_font', '0' ); // the design self-hosts Vollkorn + Figtree

	global $wp_rewrite;
	$wp_rewrite->set_permalink_structure( '/%postname%/' );
	flush_rewrite_rules();
	bct_log( 'Permalinks: /%postname%/' );

	$upload = wp_get_upload_dir();
	$files  = [
		'bct/images/farm-field.webp'      => 'Farm field',
		'bct/images/farm-tree-cutout.webp' => 'Farm tree cutout',
		'bct/videos/facebook-reel-1538920286779897.mp4' => 'Farm reel',
	];
	foreach ( $files as $rel => $title ) {
		$path = $upload['basedir'] . '/' . $rel;
		if ( ! file_exists( $path ) ) {
			bct_log( "Missing media: $rel" );
			continue;
		}
		$existing = get_posts( [ 'post_type' => 'attachment', 'meta_key' => '_wp_attached_file', 'meta_value' => $rel, 'fields' => 'ids', 'post_status' => 'any' ] );
		if ( $existing ) {
			if ( ! wp_get_attachment_metadata( $existing[0] ) ) {
				wp_update_attachment_metadata( $existing[0], wp_generate_attachment_metadata( $existing[0], $path ) );
			}
			bct_log( "Media exists: $rel" );
			continue;
		}
		$type = wp_check_filetype( $path );
		$id   = wp_insert_attachment( [
			'post_title'     => $title,
			'post_mime_type' => $type['type'],
			'post_status'    => 'inherit',
			'guid'           => $upload['baseurl'] . '/' . $rel,
		], $path );
		wp_update_attachment_metadata( $id, wp_generate_attachment_metadata( $id, $path ) );
		bct_log( "Media added: $rel (#$id)" );
	}
}

function bct_html_widget( $title, $html ) {
	return [
		'id'         => bct_id(),
		'elType'     => 'widget',
		'widgetType' => 'html',
		'settings'   => [ 'html' => $html, '_title' => $title ],
		'elements'   => [],
	];
}

function bct_container( $title, $children, $tag = 'div', $class = '' ) {
	return [
		'id'       => bct_id(),
		'elType'   => 'container',
		'isInner'  => false,
		'settings' => [
			'_title'         => $title,
			'content_width'  => 'full',
			'html_tag'       => $tag,
			'css_classes'    => trim( 'bct-con ' . $class ),
			'padding'        => [ 'unit' => 'px', 'top' => '0', 'right' => '0', 'bottom' => '0', 'left' => '0', 'isLinked' => true ],
		],
		'elements' => $children,
	];
}

function bct_save_elementor( $post_id, $data, $template_type, $page_settings = [] ) {
	update_post_meta( $post_id, '_elementor_edit_mode', 'builder' );
	update_post_meta( $post_id, '_elementor_template_type', $template_type );
	update_post_meta( $post_id, '_elementor_version', defined( 'ELEMENTOR_VERSION' ) ? ELEMENTOR_VERSION : '' );
	if ( defined( 'ELEMENTOR_PRO_VERSION' ) ) {
		update_post_meta( $post_id, '_elementor_pro_version', ELEMENTOR_PRO_VERSION );
	}
	update_post_meta( $post_id, '_elementor_data', wp_slash( wp_json_encode( $data ) ) );
	if ( $page_settings ) {
		update_post_meta( $post_id, '_elementor_page_settings', $page_settings );
	}
	delete_post_meta( $post_id, '_elementor_css' );
	delete_post_meta( $post_id, '_elementor_element_cache' );
}

function bct_upsert( $post_type, $slug, $title ) {
	$found = get_posts( [ 'post_type' => $post_type, 'name' => $slug, 'post_status' => 'any', 'numberposts' => 1 ] );
	$args  = [ 'post_type' => $post_type, 'post_name' => $slug, 'post_title' => $title, 'post_status' => 'publish', 'post_content' => '' ];
	if ( $found ) {
		$args['ID'] = $found[0]->ID;
		return wp_update_post( $args );
	}
	return wp_insert_post( $args );
}

function bct_step_content() {
	if ( ! defined( 'ELEMENTOR_PRO_VERSION' ) ) {
		throw new Exception( 'Elementor Pro is not active; run the install step first.' );
	}
	$payload = json_decode( file_get_contents( WP_CONTENT_DIR . '/bct-import/payload.json' ), true );
	$only    = array_filter( array_map( 'sanitize_title', explode( ',', (string) ( $_GET['only'] ?? '' ) ) ) );
	if ( $only ) {
		bct_step_pages( $payload, $only );
		\Elementor\Plugin::$instance->files_manager->clear_cache();
		bct_log( 'Elementor CSS cache cleared. Done.' );
		return;
	}

	/* Theme Builder header + footer, shown on the entire site. */
	$parts = [
		'header' => [ 'bct-header', 'Site header', bct_container( 'Header', [ bct_html_widget( 'Header & menu', $payload['header'] ) ], 'div', 'bct-contents' ) ],
		'footer' => [ 'bct-footer', 'Site footer', bct_container( 'Footer', [ bct_html_widget( 'Footer & help button', $payload['footer'] ) ], 'div', 'bct-contents' ) ],
	];
	foreach ( $parts as $type => [ $slug, $title, $el ] ) {
		$id = bct_upsert( 'elementor_library', $slug, $title );
		wp_set_object_terms( $id, $type, 'elementor_library_type' );
		bct_save_elementor( $id, [ $el ], $type );
		update_post_meta( $id, '_elementor_conditions', [ 'include/general' ] );
		$tb = \ElementorPro\Modules\ThemeBuilder\Module::instance();
		$tb->get_conditions_manager()->save_conditions( $id, [ [ 'type' => 'include', 'name' => 'general' ] ] );
		bct_log( "Template $type: #$id" );
	}

	$home_id = bct_step_pages( $payload );
	update_option( 'show_on_front', 'page' );
	update_option( 'page_on_front', $home_id );

	/* Site Settings > Custom CSS: let the design own the layout instead of Elementor's container defaults. */
	$kit_id = (int) get_option( 'elementor_active_kit' );
	if ( $kit_id ) {
		$settings = get_post_meta( $kit_id, '_elementor_page_settings', true ) ?: [];
		$settings['custom_css'] = bct_reset_css();
		update_post_meta( $kit_id, '_elementor_page_settings', $settings );
		bct_log( "Kit #$kit_id: reset CSS saved" );
	}

	/* Remove the default "Hello world" / "Sample Page" content. */
	foreach ( [ 'hello-world' => 'post', 'sample-page' => 'page' ] as $slug => $type ) {
		$p = get_page_by_path( $slug, OBJECT, $type );
		if ( $p ) {
			wp_trash_post( $p->ID );
			bct_log( "Trashed default $type: $slug" );
		}
	}

	\Elementor\Plugin::$instance->files_manager->clear_cache();
	bct_log( 'Elementor CSS cache cleared. Done.' );
}

/* Build the Elementor pages from the payload; $only limits it to those slugs. Returns the home page ID. */
function bct_step_pages( $payload, $only = [] ) {
	$home_id = 0;
	foreach ( $payload['pages'] as $i => $page ) {
		if ( $only && ! in_array( $page['slug'], $only, true ) ) {
			continue;
		}
		$id = bct_upsert( 'page', $page['slug'], $page['title'] );
		wp_update_post( [ 'ID' => $id, 'menu_order' => $i ] );
		update_post_meta( $id, '_wp_page_template', 'elementor_header_footer' );
		update_post_meta( $id, '_bct_meta_description', $page['description'] );

		$data   = [];
		$blocks = $page['blocks'];
		if ( 'Intro loader' === $blocks[0]['title'] ) {
			$first  = array_shift( $blocks );
			$data[] = bct_container( 'Intro loader', [ bct_html_widget( 'Intro loader', $first['html'] ) ], 'div', 'bct-contents' );
		}
		$sections = array_map( fn( $b ) => bct_html_widget( $b['title'], $b['html'] ), $blocks );
		$data[]   = bct_container( 'Page content', $sections, 'main' );
		$data[]   = bct_container( 'Page scripts', [ bct_html_widget( 'Page scripts', $page['scripts'] ) ], 'div', 'bct-contents' );

		bct_save_elementor( $id, $data, 'wp-page', [ 'custom_css' => $page['css'], 'hide_title' => 'yes' ] );
		bct_log( "Page {$page['slug']}: #$id (" . count( $sections ) . ' sections)' );
		if ( 'home' === $page['slug'] ) {
			$home_id = $id;
		}
	}
	return $home_id;
}

function bct_reset_css() {
	return <<<CSS
/* Bavarian Christmas Trees: the page designs carry their own layout, so
   Elementor's wrapper elements step out of the way. */
.bct-site .e-con.bct-con{display:block!important;padding:0!important;margin:0!important;gap:0!important;max-width:none!important;width:100%!important;min-height:0!important;border:0!important;--padding-top:0;--padding-bottom:0;--padding-left:0;--padding-right:0}
.bct-site .e-con.bct-contents,
.bct-site .elementor-location-header,
.bct-site .elementor-location-footer,
.bct-site .elementor-widget-html,
.bct-site .elementor-widget-html>.elementor-widget-container{display:contents!important}
CSS;
}
